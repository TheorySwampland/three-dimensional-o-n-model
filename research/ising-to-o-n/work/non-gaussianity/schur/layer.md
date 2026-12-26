# 隔开的两层与真面非线性预测的协方差

**研究推导，待复核。** 在[单切频](frequency.md)之外，这里只用**非负**磁窗，取两个不同的法向距离。W 和宽二荷纪录下，真硬避开还回避了整列外侧平面。把这些面全用上，得到一个直接按切向二次范数计费的上界。在[回归核](../onset/recurrent.md)的增长幂小于二时，线性预测损失和真面触及比较的余量由此有不同的长距行为。

## 上界和判据

三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在偶周期磁化率端点 $\beta_*$ 先取该温度的周期热力学极限态。假设 W，沿[磁链](../tensor/apply.md)的共同子列，二荷纪录指数 $3/2<\rho<2$。记 $g_R=2\langle s_0^1s_{Re_1}^1\rangle$，普通磁核极限为 $G$，写
$$
               J(d)=2\pi\int_0^d uG(ue_1)\,du\quad(d>0).
$$
取 $d>0$、整数 $n\ge1$，非负光滑紧支实切向窗 $c,c'$。在高度 $l_R=\lfloor dR\rfloor$ 和 $n l_R$ 两层分别放 $f,g$，格点磁权分别为 $c(j/R)/(R^2\sqrt{g_R})$ 与 $c'(j/R)/(R^2\sqrt{g_R})$。用 $X_i=\sqrt2s_i^1$，$V$ 为其协方差，$\theta$ 是关于零层 $P$ 的反射。令
$$
 \begin{aligned}
  B&=V(f,\theta g),&
  L&=\langle\mathcal L X(f),\mathcal L X(g)\rangle,\\
  H&=\mu_{f,g}(\gamma\cap P\ne\varnothing),&
  K&=V(f,g)-H .
 \end{aligned}
$$
$\mathcal L$ 是到 $P$ 上全部单点坐标的闭线性张成的投影，$B$ 是给定 $P$ 真实自旋后的两预测内积。$H$ 先在偶环面用零层及相对层计命中，热力学极限可取任一共同聚点。也可先作有限方片再扩至整面，由[出盒上界](../onset/gap.md#有限图上需要哪一项)相同，交叉项用 $f+g$ 放大。

有
$$
 \boxed{\quad 0\le\limsup_R(B-H)\le
          \limsup_R K
               \le 2\|c\|_2\|c'\|_2
                         \sqrt{\frac{J(d)J(nd)}n} .\quad}             \tag{1}
$$
这里 $K$ 是原真空中的普通桥质量。

另假设 $G(te_1)=t^{\beta-3+o(1)}$ 于无穷远，$1<\beta<2$。取同一非负切向窗 $c=c'=M^{-1}b(\cdot/M)$，$\|b\|_2=1$，$b$ 光滑紧支。则
$$
 \boxed{\begin{aligned}
  \lim_{M\to\infty}\lim_R(B-L)
        &=J(d)+J(nd)-J((n+1)d)\xrightarrow[n\to\infty]{} J(d)>0,\\
   0\le \limsup_{M\to\infty}\limsup_R(B-H)
        &\le n^{\beta/2-1+o(1)}\xrightarrow[n\to\infty]{}0 .
 \end{aligned}}                                                     \tag{2}
$$
故若能证明在一列 $n\to\infty$ 上
$$
       B-H\ge c_* (B-L)-o(1)
                    \qquad (c_*>0)
$$
按同一次序成立，即可排除这类回归核。这里比较的是两窗的**混合项**。即便知道同窗的二次型比较，也不能用极化直接推出这份下界。下文不假设任何一般割的 Schur 比较。

## 用整列平面作软衰减

先说明 (1) 中的符号。$B-H$ 在有限反射图已非负，由[真实条件协方差的逐项上界](../../continuity/predict-ward.md#一任意共同的观测集)即得。对第二步只需在磁链极限使用 $V(f,g)\ge B$，因为 $G$ 是正 Yukawa 混合，两个同侧点的距离不大于将一个点反射后的距离。以下 (1) 的第二个不等号只要求这个极限意义。

给定整数 $j\ge0$，同时在第 $0,-l_R,\ldots,-j l_R$ 层上放非负紧支光滑面钟，各自的实际速率为相应面密度除以 $R^2 b_R$，$b_R$ 为二荷单位。每条避开两张分隔面的桥从未到达这些层，因此 $K$ 至多是全桥按这些钟的总时间作指数衰减后的质量。由[宽纪录薄端定理 (2)](../replica/roughend.md#结论)，可先取格距极限。令各面上的密度同时趋向无穷，所得上界为
$$
      G(f_*,g_*)-\langle \Pi_j f_*,\Pi_j g_*\rangle_G ,
                                                                    \tag{3}
$$
星号表相应连续面窗，$\Pi_j$ 是在 $G$ 内积下向 $0,-d,\ldots,-jd$ 诸层的磁窗闭张成作投影。

具体地，在每个面先固定一个紧区光滑非负权 $v$，记 $T$ 为这些面上从 $L^2$ 乘 $\sqrt v$ 得到面磁窗的映射。$T$ 有界，由 $\rho<2$ 的行和界即得。把磁链常数吸收到公共剂量 $t$ 后，损失是 $T(t^{-1}I+T^*T)^{-1}T^*$ 的双线性型。送 $t\to\infty$ 得到至 $\overline{\operatorname{ran} T}$ 的投影。令正权区单调扩至各个整面，投影强收敛即可。再送 $j\to\infty$，(3) 仍给上界。这一论证从非负两端开始，只在连续投影上使用算子收敛。

## 法向序列的线性预测

写 $\widehat G(p)=\int (|p|^2+\lambda)^{-1}d\sigma(\lambda)$，$s=\sqrt{|k|^2+\lambda}$，$dm_k=d\sigma(\lambda)/(2s)$。对每个非零切频 $k$，有有限正测度 $dm_k$，定义 $A_t(k)=\int e^{-ts}dm_k$。由球面径向积分，
$$
    J(t)=\int \frac{1-e^{-t\sqrt\lambda}}{2\sqrt\lambda}\,d\sigma(\lambda),
     \qquad
    J_k(t)=A_0(k)-A_t(k)\le J(t),
                                                                    \tag{4}
$$
零质量处取连续值。$J$ 有限由短距界，且 $J_k(t)\to J(t)$ 当 $k\to0$。对固定 $j$，(3) 按切向 Fourier 变换分解成
$$
   \int \overline{\widehat c(k)}\widehat c'(k)\,D_j(k)\,d^*k,
   \qquad d^*k=dk/(2\pi)^2 ,
$$
其中 $D_j(k)$ 是协方差列 $A_{|i|d}(k)$ 在编号 $1,n$ 两处对编号 $0,-1,\ldots,-j$ 回归后的残差内积。确实有限层的 Gram 矩阵逐频正定，各列的权在零频附近局部可积。先在紧频环带做逐频投影，再用光滑窗的 Fourier 稠密性即可，亦见[单频比](frequency.md#格点的单频比)。由 $|D_j(k)|\le A_0(k)$，可把 $j\to\infty$ 移进积分。

下面证明对所有 $k\ne0$，
$$
        0\le D_\infty(k)\le 2\sqrt{J_k(d)J_k(nd)/n} .               \tag{5}
$$
固定 $k$ 后，$A_{|i|d}(k)$ 为 $q^{|i|}$ 对 $q=e^{-ds}\in[0,e^{-d|k|}]$ 的有限正混合。先取支撑在 $(0,1)$ 的有限离散混合。法向圆周谱为
$$
                W(\omega)=\sum_{i=1}^r
                c_i\frac{1-q_i^2}{|1-q_i e^{\mathrm i\omega}|^2},
   \qquad c_i>0,\qquad 0<q_1<\cdots<q_r<1.
$$
关于 $2(1-\cos\omega)$，这是若干正系数简单分式之和，极点在 $-(1-q_i)^2/q_i$，严格递减于相邻极点之间，每个间隙恰有一个零点。故
$$
      W(\omega)=|A(e^{\mathrm i\omega})|^2,\qquad
      A(z)=a_0\,\frac{\prod_{i<r}(1-p_i z)}
                            {\prod_{i\le r}(1-q_i z)},
  \qquad q_i<p_i<q_{i+1},\quad a_0>0.
$$
在 $A(z)$ 的部分分式 $\sum_i b_i/(1-q_i z)$ 中，每个 $b_i>0$，由代入 $z=1/q_i$ 后的符号即见。因此 Taylor 系数 $a_j=\sum_i b_i q_i^j$ 非负且不增。

用正交单位序列 $\xi_i$ 实现 $U_i=\sum_{j\ge0}a_j\xi_{i-j}$。$1/A$ 也在闭单位圆的邻域解析，故 $i\le0$ 的 $U_i$ 与同范围的 $\xi_i$ 闭张成相同。于是 $D_\infty=a_0 a_{n-1}$。对 $U_1-U_0$ 只留 $\xi_1$，对 $U_n-U_0$ 只留 $\xi_1,\ldots,\xi_n$，得
$$
       a_0^2\le 2J_k(d),\qquad
        n a_{n-1}^2\le \sum_{i=0}^{n-1}a_i^2\le 2J_k(nd).
$$
这就证明离散版。一般混合用同一 $[0,q_*]$、$q_*<1$ 中的有限混合弱逼近，可要求所有逼近点严格为正。圆周谱一致收敛且有共同严格正下界。于是序列空间上这些内积一致等价于 $\ell^2$，对任何固定向量向过去作投影的残差平方范数也收敛，由逐项比较两种范数再取下确界可见。极化即得 (5)。结合 (4) 对两份切向窗用 Cauchy，证得 (1) 的上界。

## 宽切向窗

在 (2) 的额外假设下，$A_0(k)\to\infty$ 于 $k\to0$，因为
$\int_0^\infty uG(ue_1)\,du=\infty$。固定 $n,M$，按[镜面窗 (4)](../onset/gap.md#硬命中至少收回线性预测)的逐频投影公式，格距极限的 $B-L$ 是 $|\widehat c|^2d^*k$ 对下式的积分，
$$
 A_{(n+1)d}(k)-\frac{A_d(k)A_{nd}(k)}{A_0(k)}
       =J_k(d)+J_k(nd)-J_k((n+1)d)
                       -\frac{J_k(d)J_k(nd)}{A_0(k)} .
$$
不同层的交叉项可先对固定有限组层的和使用该投影收敛，再极化。所列乘子非负，因 $e^{-ds}$ 和 $e^{-nds}$ 同向。又由 (4) 其上界为 $J(d)$，故 $M\to\infty$ 时只需取零频极限。$J'(t)=2\pi tG(te_1)\to0$，$J(t)=t^{\beta-1+o(1)}$，(1) 给出 (2) 余下各式。

(5) 使用了全部外侧层预测，和只在真零层上计算的 $L$ 不同。若仅用一层，由同一计算，宽窗下硬避开的上界是 $J(d)+J(nd)-J((n-1)d)$，会趋于 $J(d)$，看不出 (2) 两份量的差。
