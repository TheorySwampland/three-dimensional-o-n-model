# 宽度二的锥管稳定条带与二次谐波

考虑[原点集中质量例子](cone-loss.md)的两个参数推广，改变混合系数并重复拼接。可以同时保持以下性质。

* 每点为同一维数的单位球面自旋，权重有共同 $O(N)$ 对称。
* 每个因子只涉及一个相邻列对，且各点积的幂级数系数非负。
* 对任意逐点向量外场都有乘积 Lorentz 锥管稳定逼近。

这三条合在一起，仍容许两条相距任意远的真键的能量协方差与跨端二点平方之比按指数增长。其符号随距离交替。对[二次谐波四点检验](../quadrupole.md#判据)，偶数距离严格违反正号检验，奇数距离严格违反带一个负号的检验。各相邻列对上有额外多项式因子，因此这些结果**没有否定**指数中只有两体铁磁相互作用时的比较。

## 相邻两列

取整数 $N\ge2$，$0<\rho<1$，写
$$
              \delta=1-\rho,\qquad \kappa=1-\delta^2=2\rho-\rho^2 .
$$
令 $S,T$ 为相邻列各自的自旋之和，$A=N+|S|^2,\ B=N+|T|^2$。使用因子
$$
        W_\rho(S,T)=1+A+B+\delta^2 A B+2\rho S\cdot T .              \tag{1}
$$
由于 $|2 S\cdot T|\le |S|^2+|T|^2$，该因子严格正。$\rho=1/2$ 即为[前例式 (1)](cone-loss.md#模型及结论)的括号，前例允许第二列有不同的点数及整体归一化。这里每列恰有两个自旋，都用不归一化的和。

先说明
$$
             \exp[(|S|^2+|T|^2)/2]\, W_\rho(S,T)                     \tag{2}
$$
可以按前例的方式构造，并且各相邻列对可同时使用。把前例[辅助源的行列式](cone-loss.md#保持整个乘积锥的构造)中的矩阵 $R$ 换成
$$
       R_\rho=\begin{pmatrix}1&\sqrt{\rho}\\
                        \sqrt{\rho}&1\end{pmatrix}\otimes I_d .
$$
则用同一对 Clifford 矩阵块 $\mathcal P,\mathcal Q$ 有
$$
      \det(I+\mathcal P R_\rho\mathcal Q R_\rho)
             =\big(1+u^2+v^2+2\rho u\cdot v+\delta^2 u^2 v^2\big)^d .
$$
确实提出最右侧的 $R_\rho$ 后，用对角块积减非对角块积得到
$$
   (\delta^{-1}+u^2)(\delta^{-1}+v^2)
       -\rho\big[u^2v^2-2\delta^{-1}u\cdot v+\delta^{-2}\big],
$$
省略单位阵。乘回行列式时括号乘 $\delta$ 后取 $d$ 次幂。$R_\rho$ 可逆，故前例的正实部论证适用。最高项在未来锥上不消失，因为 $\delta>0$。

每个列对使用独立的一组辅助变量。在全部辅助源多项式与独立单点配分的积上，每个列对都施行[前例的热算子 (5)](cone-loss.md#保持整个乘积锥的构造)，此次第二列每点的系数也为一。各算子交换，按[波算子闭包](../../continuity/cone-heat.md#陈述)逐次保留稳定性。将所有真实点的源导数移入球面积分后，共享一列的不同算子都只读到该列自旋之和，各自对本身的辅助源作平移和热流。因此所得因子恰是各个 (2) 的积。取极限和实边界特化同前例。可再加任意真正的铁磁两体指数作用，保持上述锥管稳定逼近。

## 精确传递

在 $0,\ldots,\ell$ 这 $\ell+1$ 列中，$\ell\ge1$，记第 $i$ 列自旋为 $s_{i,1},s_{i,2}$。统一写单列读数
$$
 S=s_1+s_2,\qquad C=s_1\cdot s_2,\qquad A=N+2+2C.
$$
以独立两球面按 $e^{|S|^2}$ 重权后得到的概率律为 $\mu$。条带的概率律正比于
$$
     \prod_{i=0}^{\ell}d\mu_i\,
                   \prod_{i=0}^{\ell-1} W_\rho(S_i,S_{i+1}).
$$
其归一常数记为 $\mathcal Z_\ell$。与各 (2) 的积相比，只需在两端各补上一份 $e^{|S|^2/2}$，即一条真铁磁键及常数。

将 (1) 作为 $L^2(\mu)$ 上的对称积分算子 $U$。它是正交子空间上两个算子的直和，其余空间上为零。

* 在 $\operatorname{span}(1,A)$ 上，核为 $1+A+B+\delta^2 A B$，行列式为 $-\kappa V$，其中 $V=\operatorname{Var}_\mu(A)>0$。这是因为在生成列 $(1,A)$ 中，核的系数矩阵行列式为 $-\kappa$，而 Gram 矩阵行列式为 $V$。
* 在 $S$ 的 $N$ 个坐标的张成空间上，本征值为
  $$
             v=\frac{2\rho m}{N},\qquad m=\mu(|S|^2)>0 .
  $$
  这是 $2\rho S\cdot T$ 的贡献，各坐标互相正交，范数平方 $m/N$。

因此对于任意实单列函数 $f=f(C)$，只要 $f\in L^2(\mu)$，有
$$
     \boxed{\quad
      \operatorname{Cov}_\ell(f(C_0),f(C_\ell))
        =\frac{\operatorname{Cov}_\mu(f,A)^2}{V}
             \frac{(-\kappa V)^\ell}{\mathcal Z_\ell^2}.
           \quad}                                                      \tag{3}
$$
确实 $\mathcal Z_\ell=\langle1,U^\ell1\rangle_\mu$。将 $1,f$ 两列在 $U^\ell$ 下配对，所得二阶矩阵行列式就是 $\mathcal Z_\ell^2$ 乘所求协方差。$f$ 在奇空间上投影为零，投影到正交规范基 $1,(A-\mu(A))/\sqrt V$ 后，两列坐标行列式为 $\operatorname{Cov}_\mu(f,A)/\sqrt V$。这就给出 (3)。

令 $a,b$ 为首列两点，$c,d$ 为末列两点。由列内交换对称，全部跨端二点相同，等于
$$
    g_\ell=\langle s_a\cdot s_c\rangle_\ell
         =\frac14\langle S_0\cdot S_\ell\rangle_\ell
         =\frac{m v^\ell}{4\mathcal Z_\ell}.                            \tag{4}
$$
所以
$$
 \frac{\operatorname{Cov}_\ell(C_0,C_\ell)}
      {\langle s_a\cdot s_c\rangle_\ell\langle s_b\cdot s_d\rangle_\ell
           +\langle s_a\cdot s_d\rangle_\ell\langle s_b\cdot s_c\rangle_\ell}
    =\frac{2 V}{m^2}\left(-\frac{\kappa V}{v^2}\right)^\ell .            \tag{5}
$$
取固定充分小的 $\rho>0$，则 $\kappa V/v^2>1$，因为 $\kappa\sim2\rho$ 而 $v$ 正比于 $\rho$。于是有[两键平方积上界](../../dimer-hit/amplification.md#等价定理)所不容许的严格指数增长。固定 $\ell=1$ 后让 $\rho\downarrow0$，只需四点就可使负比值绝对值无界。固定 $\ell=2$ 则只需六点就可使正比值无界。

## 二次谐波的两个符号

选任意复二次球谐 $Z$，按球面概率归一为 $\int|Z|^2=1$，写
$$
   G_{ij}=\langle Z_i\bar Z_j\rangle_\ell,\qquad
             H(x)=\frac{N x^2-1}{N-1}.
$$
例如可用[二次荷的多平面选择](../quadrupole.md#二次多项式的选择)。在一列固定点积后，共同正交旋转平均 $Z_1\bar Z_2$ 给 $H(C)$。这是因为平均是关于点积的二次带状球谐，在一处的值为一。也可用二次齐次调和多项式对应的无迹对称矩阵直接收缩。

每个外端列只出现在相邻的一个 (1) 中。非标量项关于该列的两个自旋一起反号为奇，而二次谐波读数是偶的。故算这批读数时可独立转动两端，得到
$$
 \begin{gathered}
    G_{ad}=G_{cb}=0,\qquad
    G_{ab}=\langle H(C_0)\rangle_\ell,\quad
    G_{cd}=\langle H(C_\ell)\rangle_\ell,\\
   \langle Z_a Z_c\bar Z_b^2\rangle_\ell
       =\langle Z_a Z_c\bar Z_d^2\rangle_\ell=0,\qquad
   \langle Z_a Z_c\bar Z_b\bar Z_d\rangle_\ell
       =\langle H(C_0) H(C_\ell)\rangle_\ell .
 \end{gathered}
$$
在 $\ell=1$ 时两端使用同一个 (1)，去掉关于任一端为奇的那项后同样成立。

有 $\operatorname{Cov}_\mu(H,A)>0$。确实 $H$ 是 $|C|$ 的严格递增函数，且
$\mathbb E_\mu[C\mid |C|]=|C|\tanh(2|C|)$ 也严格递增，$|C|$ 非退化。因此，取 $\epsilon=\pm1$ 后，
$$
 \begin{aligned}
   &\Re\langle Z_a Z_c(\bar Z_b+\epsilon\bar Z_d)^2\rangle_\ell
      -2(G_{ab}+\epsilon G_{ad})(G_{cb}+\epsilon G_{cd})\\
    &\hspace{18mm}=
        2\epsilon\,\frac{\operatorname{Cov}_\mu(H,A)^2}{V}
                          \frac{(-\kappa V)^\ell}{\mathcal Z_\ell^2}.
 \end{aligned}                                                        \tag{6}
$$
奇数 $\ell$ 对 $\epsilon=-1$ 严格正。偶数 $\ell$ 对 **$\epsilon=1$** 已严格正，直接违反[正号二次四点检验](../quadrupole.md#判据)。特别是不能只用上一节的负协方差就判定正号式违例。

在上面固定的小 $\rho$ 下，即使允许误差 $O(g_\ell^{2-o(1)})$，沿偶数 $\ell$ 仍有严格违例。由 (4) 和核的有界性，$\mathcal Z_\ell\le\|U\|^\ell$，故 $|\log g_\ell|=O(\ell)$。而 (6) 的正部在适用的奇偶子列上除以 $g_\ell^2$ 恰为常数乘 $(\kappa V/v^2)^\ell$。

每个固定的严格违例也可在相邻列的自旋间补足够小的正铁磁两体指数作用，保留严格性、锥管稳定性和非负幂展开。这只用有限球面积分的连续性。因而单单要求指数中的真边本身已连通也不能推出所试的比较。这里始终保留了 (1) 中的额外多项式因子。
