# 全格临界点的 Gram 涨落

**研究推导，待复核。** 三维零场最近邻单位球面，取[周期磁化率端点](../../continuity/endpoint.md) $\beta_*(N)$ 和该文的平移不变态。也可取 $\beta_{\rm ord}(N)$ 的平移及内部不变态，用[两端点的相同估计](../../continuity/many-field.md#一各点对的矩)。体积极限在每个 $N$ 已取过。下文取 $N$ 充分大，记
$$
   C_{ij}=s_i\cdot s_j,\qquad g_{ij}=\mathbb E C_{ij},\qquad
   D_{ij}=\sqrt N(C_{ij}-g_{ij}).
$$
用 $\mathcal L$ 表正格点 Laplace 算子，$\lambda$ 为其符号，$b_0=\int\lambda^{-1}$，积分用对偶环面的概率 Haar 测度。$K=(b_0\mathcal L)^{-1}$ 指无质量格林核，$K_{ii}=1$。用 $k_i$ 表以 $K$ 为 Gram 矩阵的实 Hilbert 空间向量，$k_f=\sum_i f_i k_i$。在其对称张量平方中定义
$$
 B_{fh}=k_f\odot k_h,\qquad
 \mathcal P=\text{向 }\overline{\operatorname{span}}\{k_i\otimes k_i\}
                                 \text{ 的正交投影}.
$$
$\odot$ 是两种次序的平均。特别地 $B_{ij}=k_i\odot k_j$。

## 结论

取 $1\le R\le N^{1/4}$。令 $f,h$ 支在边长 $O(R)$ 的盒内，$|f_i|,|h_i|\lesssim R^{-5/2}$。它们可不同号。用 $D(f,h)$ 表双线性读数。令 $F$ 是固定有限个这类读数 $D(f_a,h_a)$ 的函数 $\varphi$，可以取有界一阶导数的有界 $C^1$ 函数，或直接取一个读数。则
$$
 \boxed{\quad
 \left|\mathbb E [D(f,h) F]
    -2\sum_a\langle(1-\mathcal P) B_{fh}, B_{f_a h_a}\rangle
                                          \,\mathbb E\partial_a\varphi\right|
   \lesssim R^2 N^{-3/8}+ R^{5/2}N^{-1/2}
                      +R^3 N^{-3/4}\log^2(2N) .
       \quad}                                                       \tag{1}
$$
常数可依赖窗数、盒及权的上界和函数与一阶导数上界。特别 $R=o(N^{3/16})$ 时，全部协方差都有趋零的绝对误差，有限表在特征函数意义下也与该协方差的中心高斯表相差趋零。可沿协方差收敛列直接用极限中的高斯分部积分，左端的一致可积性由下文二阶界得到。

固定有限图的[受约束鞍点](../../dimer-hit/cubic/cross.md#结论)已有同一投影形式。该处误差依赖顶点数。这里把[局部能量方程](../../phase-diagram/leg.md)与[截断对角测试](../../phase-diagram/diagonal.md)用于全格，多出的一项估计是对测试的**每一行用磁二点范数**。特别不需要截断时真自旋的边界条件接近自由边界。

## 单行的任意固定次矩

以下 $|i|$ 是格点最大范数。置
$$
        \sigma(u)^2=\sum_{ij}\frac{|u_i u_j|}{1+|i-j|}.
$$
用到的二点输入为，若 $b=\beta/N,\ \rho=N^{-3/4}\log(2N)$，则
$$
   g_{ij}\lesssim (1+|i-j|)^{-1},\qquad
     |b-b_0|+\|g-K\|_\infty\lesssim\rho.                              \tag{2}
$$
第一项用[周期红外及逐点比较](../../continuity/prediction.md#逐点的尺度比较)，点积规范的红外常数受 $N/\beta$ 控制，$\beta\ge N/6$。也可在频谱上用边长 $r$ 的盒和至多 $C r^2$，再用反射的点态比较。第二项用[大分量窗口 (1)](../../phase-diagram/mass.md#一结论)，两个温度都不超过 $Nb_0$ 且二点不可和。按该文 (3) 前的正谱差积分，代入改进后的窗口即可。

对任意有限实表 $u$ 有
$$
 \|D(i,u)\|_p\le C_p \sigma(u)\quad(1\le p<\infty),\qquad
 \|D(f,h)\|_2\le C\sigma(f)\sigma(h).                                \tag{3}
$$
第二个估计正是[内积的极化 (4)](gram.md#半径和-gram-矩阵)及 (2)。为证第一个，归一化 $\sigma(u)=1$，把 $s_i$ 固定到第一坐标方向。给 $D(i,u)$ 加任意实参数 $t$，写 $H(t)=\log\mathbb E e^{tD(i,u)}$，带权均值为 $\mathbb E_t$。固定以后仍是同轴实场，允许有号。由[纵横协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)，
$$
  H''(t)\le \frac N{N-1}\mathbb E_t\left|\sum_{j\ne i}|u_j|s_j\right|^2 .
$$
确实余下横轴等价，对有号窗先取绝对值，固定点不参与协方差。可以在有限周期图应用再过极限。右端长度平方记 $W$，它不依赖固定点的绝对方向。由[非负窗长度矩 (3)](gram.md#半径和-gram-矩阵)，$\log\mathbb E e^{c N W}\le C N$，只须把各阶矩上界与 $C\chi_N^2/N$ 比较。指数倾斜的相对熵为 $tH'-H$，故
$$
      H''\le C(1+(tH'-H)/N) .
$$
在 $|t|\le1$ 上积分，或用 $(tH'-H)'=tH''$，得到 $H(t)\le C t^2$。这给出 (3)。以下还用 $\sigma(f_a),\sigma(h_a)\lesssim1$，
$\|f_a\|_1,\|h_a\|_1\lesssim\sqrt R$。

## 取出一阶响应

置 $A_{ij}=\mathbb E[D_{ij}F]$。对有限窗 $u$ 有
$|A(i,u)|\lesssim\sigma(u)$。定义行误差的两项尺度 $\epsilon=N^{-1/2}$ 和上文的 $\rho$。对每个 $i,j$ 有
$$
 \begin{split}
  b_0\mathcal L_i A_{ij}
    &=-d_i K_{ij}
       +\sum_a (\mathbb E\partial_a\varphi)
          \left[f_{a,i}(K h_a)_j+h_{a,i}(K f_a)_j\right]+E_{ij},\\
    |E(i,u)|&\lesssim \epsilon\,\sigma(u)+\rho\,\|u\|_1 .             \tag{4}
 \end{split}
$$
$d_i$ 是某个有界数表。系数的精确值对求解无关，因为 $A_{ii}=0$。

核对方程。对 $C_{ij}$ 在第 $i$ 点作球面分部积分，得到
$$
 \mathbb E\left[
 \left((1+b\sum_{l\sim i}C_{il}) C_{ij}
                    -b\sum_{l\sim i}C_{lj}-\mathbf1_{i=j}\right)F\right]
   =\frac1N\mathbb E[(C_{ij}-\mathbf1_{i=j})F+
                             \nabla_i C_{ij}\cdot\nabla_i F].
$$
含对角时两边为零。减去 $F$ 换成均值的式子，乘 $\sqrt N$。左边的一次项是
$$
  b\mathcal L_i A_{ij}+
     (1+b\sum_{l\sim i}g_{il}-6b)A_{ij}
                          +b\sum_{l\sim i}A_{il}\ g_{ij}.
$$
括号为 $O(\rho)$，因为 $b_0\mathcal L K=I$。第一项把 $b$ 换成 $b_0$，第三项把 $g$ 换成 $K$，误差均在 (4) 内。二次项为
$\epsilon b\sum_{l\sim i}\mathbb E[D_{il}D_{ij}(F-\mathbb EF)]$，对 $j$ 用窗 $u$ 后由 (3) 的四、四、二次矩及 Hölder 控制。右边无梯度项只是 $A/N$。

梯度部分按链式法则每项为
$$
 f_{a,i}\,\mathbb E\left[\partial_a\varphi
              \{ C(j,h_a)-C_{ij} C(i,h_a)\}\right]
               \quad\text{加上交换 }f_a,h_a\text{ 的一份}.
$$
由 (2)、(3)，在 $L^2$ 中，
$$
 \begin{aligned}
  \|(C-K)(u,h_a)\|_2&\lesssim
                          \epsilon\sigma(u)+\rho\sqrt R\,\|u\|_1,\\
  \|(C-K)(i,u)\|_2&\lesssim\epsilon\sigma(u)+\rho\|u\|_1 .
 \end{aligned}
$$
故这两处 $C$ 和单独的 $C(j,h_a)$ 均可换成 $K$。乘积先将 $C(i,u)$ 换成 $K(i,u)$，$\|C(i,h_a)\|_2\lesssim1$。又 $|K(i,u)|\lesssim\sigma(u)$，最后乘回 $|f_{a,i}|\lesssim R^{-5/2}$，全部误差满足 (4)。主项中所有按 $K_{ij}$ 成比例的导数都收入 $d_i$。即得 (4)。

## 减去投影解

设
$$
     A^0_{ij}=2\sum_a \mathbb E\partial_a\varphi\
           \langle B_{ij},(1-\mathcal P)B_{f_a h_a}\rangle .
$$
它对称、对角为零、$|A^0(i,u)|\lesssim\sigma(u)$。在 (4) 中它满足无误差的方程，允许 $d_i$ 改变。事实上
$b_0\mathcal L_i\langle B_{ij},k_l\otimes k_l\rangle
=\mathbf1_{i=l}K_{ij}$。因此投影部分每一行施加 $b_0\mathcal L_i$ 以后仍正比于 $K_{ij}$，先在有限组合上算，再用 $j=i$ 识别乘数的极限；这里先对第一个变量作用，再令两者相等。

置 $U=A-A^0$，于是
$$
    b_0\mathcal L_i U_{ij}=-a_i K_{ij}+E_{ij},\qquad
       U=U^\top,\quad U_{ii}=0,\quad |U(i,u)|\lesssim\sigma(u).        \tag{5}
$$
以下给出逆估计，不用平移不变性或有限支集假设。所有行界可由截断延至绝对可和的测试。

## 对角测试的逐行费用

有
$$
             \|a\|_\infty\lesssim
                      r^{-3/2}+\epsilon\sqrt r+\rho r\qquad (r\ge4).
                                                                        \tag{6}
$$
取[对角测试 (6)](../../phase-diagram/diagonal.md#三修正截断造成的系数误差)的 $T$，中心任取，平移到零，格林核取 $K$。由该文 (1)，$\sum_j T_{ij}K_{ij}=\mathbf1_{i=0}$，且 $\sum_{ij}|T_{ij}|\lesssim r$。这里还需
$$
 \sum_i\sigma(T_{i,\cdot})\lesssim\sqrt r,\qquad
  \left|b_0\sum_{ij}T_{ij}\mathcal L_i U_{ij}\right|
                                                    \lesssim r^{-3/2}. \tag{7}
$$
逐一说明。该文的
$T_{ij}=2\chi_i\chi_j\Phi_{ij}+T'_{ij}$，修正项及其第一变量 Laplace 分别逐点为 $O(r^{-5}),O(r^{-7})$，支撑在尺度 $O(r)$ 的盒上。半径 $l\ge1$ 盒指标的 $\sigma$ 至多 $Cl^{5/2}$，故修正项对 (7) 的费用各至多 $C\sqrt r,C r^{-3/2}$，后者已把 Laplace 分部到 $T'$。

对主项，用[双格林核差分界 (5)](../../phase-diagram/diagonal.md#二未截断的核)。在 $1+\max(|i|,|j|)\asymp l$，写 $d=1+|i-j|$，有
$$
        |\Phi_{ij}|\lesssim l^{-5}+l^{-4}/d,\qquad
   |\nabla\Phi_{ij}|\lesssim l^{-6}+l^{-4}/d^2.
$$
逐行再对 $d\le Cl$ 分二进壳，用上述盒指标估计，分别有 $\sigma$ 上界 $Cl^{-5/2}$ 和 $Cl^{-7/2}$。第一项乘 $O(l^3)$ 行再求壳和就是 (7) 首式。第二式利用 $U$ 对称性把算子换成两变量 Laplace 之和作用于 $\chi_i\chi_j\Phi_{ij}$。两阶全落在 $\Phi$ 时只给对角项，由 $U_{ii}=0$ 取消。其余项只在 $l\asymp r$，上式两种行界分别再付 $C r^{-2},C r^{-1}$。用 (5) 的行费，总计 $O(r^{-3/2})$，得到 (7)。将 $T$ 乘 (5) 求和，按 (4)、(7) 即证 (6)。取 $r=N^{1/4}$ 取整得 $\|a\|_\infty\lesssim N^{-3/8}$。

## 同时放热两个端点

取距离 $d=|i-j|\ge1$ 的两个点，$w=\mathbf1_i-\mathbf1_j$，$w_t=e^{-t b_0\mathcal L}w$。写
$l=(1+t)^{1/2}$，$m=\min(1,d/l)$。有
$$
    \|w_t\|_1\lesssim m,\qquad
    \|w_t\|_\infty\lesssim m l^{-3},\qquad
       \sup_x(K|w_t|)_x\lesssim m/l,\qquad
                        \sigma(w_t)\lesssim m/\sqrt l .
$$
前两式由三维热核和一阶差分的点态界 $C_p l^{-3-h}(1+|x|/l)^{-p}$，$h=0,1$，在连结两点的最短路求和并与平凡界取小。这个核界在 $t\ge1$ 时由 Fourier 积分将动量缩放 $l$ 倍，乘子及各阶导数有高斯衰减，再分部积分得到；$t\le1$ 用原环面即可。后二式用 $1/(1+|x|)$ 在距离 $l$ 内外分开估计。

现在 $w^\top U w=-2U_{ij}$。把 $w_t^\top U w_t$ 从零时微分至 $t=N$，用对称性把两个导数都放到第一指标。终值由有界性至多为 $C d^2/N$。由 (4)–(6)，
$$
 \begin{aligned}
   |U_{ij}|&\lesssim d^2/N+
          \int_0^N m^2\left(N^{-3/8}/l+\epsilon/\sqrt l+\rho\right)dt\\
       &\lesssim d N^{-3/8}+d^{3/2}\epsilon+
                                             d^2\rho\log(2N).
 \end{aligned}
$$
这里用 $m^2$ 而非 $m$，使第一项积分在 $l>d$ 没有对数。最后对 $f_i h_j$ 的绝对值求和，支撑内 $d\lesssim R$，$\|f\|_1\|h\|_1\lesssim R$，正好得到 (1)。
