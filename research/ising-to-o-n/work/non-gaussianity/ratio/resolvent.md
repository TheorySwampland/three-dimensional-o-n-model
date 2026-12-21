# 排除一类可有任意长平台的磁二点形状

**研究稿，待复核。** 三维最近邻临界自由 XY，假设 W。考虑实际普通二点有以下附加形状
$$
        G_{\rm lat}(x)=\int_{[1,\infty)} J_L(x)\,d\mu(L),\qquad
           J_L=(-\Delta_{\rm lat}+L^{-2})^{-1}(0,\cdot),            \tag{1}
$$
其中 $\mu$ 是有限正测度。令节点为所有满足 $\mu([S,2S))>0$ 的二进数 $S$。只假定在这些节点上
$$
          X_S/X_T\lesssim(S/T)^\gamma
                 \quad(S<T\text{ 均为节点}),\qquad\gamma>0.          \tag{2}
$$
则 $p_+\le3/2$。没有假设 $b_R/P(Re_1)$ 有界，节点间允许任意大的间隔。该结论用到了单位自旋的单臂与反射不等式。单靠协方差形状 (1)–(2) 并不能推出此上界。

一个变体允许把 (1) 的右边乘以 $1+O(|x|^{-\xi})$，$\xi>0$，仅要求在大距离成立，对各方向一致。此时另要求每对相邻节点 $S<T$ 有 $\log(T/S)=o(\log S)$。两种形式均未在原格点模型中证明。

## 区间内的两项

取 $S<T$ 为相邻节点，写 $W_T=\mu([T,\infty))$。由[格点质量混合 (1)–(2)](../../os/mixture.md#三维格点的质量混合)，
$$
         X_r\asymp \int\min(r^2,L^2)\,d\mu(L),\qquad
         X_r\asymp X_S+r^2 W_T \quad(S\le r\le T).                  \tag{3}
$$
变体中的有界距离贡献用 $X_r\to\infty$ 即可忽略。于是[磁化率节点判据](node.md#一个判据)的前两项成立。节点无界，否则与磁化率发散矛盾。

设 $D$ 是该判据给出的平台末端，$d=\log_2(D/S)\to\infty$。此时 $T/S\to\infty$，故由 (2)、(3)
$$
                W_T\asymp X_T/T^2\asymp X_S/D^2.                   \tag{4}
$$
只须核实中段 $S2^{\theta d}\le R\le D2^{-\theta d}$ 的[磁二点条件 (2)](step.md)，$\theta>0$ 固定。

## 两个基本解估计

对 $L\ge1$，$r=|x|_\infty\ge1$，
$$
                   J_L(x)\le C r^{-1}\exp(-c r/L).                 \tag{5}
$$
用[同一热核](../../os/mixture.md#三维格点的质量混合)的时间积分。对绝对值最大的坐标，将一维 Fourier 积分平移虚高 $a=c_0\min(1,r/t)$，方向使指数衰减，利用周期性。热核上界比 $C(1+t)^{-1/2}$ 多一因子 $\exp(-ar+2t(\cosh a-1))$。取 $c_0$ 小，三维乘积至多
$$
           C(1+t)^{-3/2}\exp\{-c\min(r,r^2/t)\}.
$$
乘 $e^{-t/L^2}$，用一半指数提出 $\exp(-c'r/L)$，余项按 $t<r$ 和 $t\ge r$ 积分即得 (5)。

当 $R\to\infty,\ R/L\to0,\ x/R\to y\ne0$，
$$
                    R J_L(x)\longrightarrow1/(4\pi |y|_2).         \tag{6}
$$
按 $t=R^2s$ 缩放，三维热核乘 $R^3$ 后由 Fourier 缩放趋于 $(4\pi s)^{-3/2}e^{-|y|_2^2/(4s)}$。在 $0<s\le1$ 用该文的二阶分部积分界于绝对值最大的坐标，余下两维用通常上界，得 $C_y s^{-1/2}$，在 $s\ge1$ 用 $Cs^{-3/2}$。故可积分取极限。收敛在分离紧集及本页 $L\ge T$ 上一致。

## 中段的磁误差

在固定倍率的 $|x|_\infty\asymp R$ 处，(3)、(5) 给
$$
     \int_{L<2S} \big(1+(R/L)^8\big)\,J_L(x)\,d\mu(L)
              \lesssim \frac{X_S}{R S^2}\exp(-c R/S).              \tag{7}
$$
确实 $\int_{L<2S} L^2d\mu\lesssim X_S$，对剩余的多项式因子保留一半指数即可。与 $W_T/R$ 比较，由 (4) 知 (7) 相对误差快于任意 $2^{-A d}$。在 $L\ge T$ 的部分用 (6)，得到 $g_R\sim W_T/(4\pi R)$ 且 $g_{\lfloor vR\rfloor}/g_R\to1/v$。

对精确的 (1)，离开原点及其三步邻域时，$\Delta_{\rm lat}^4 J_L=L^{-8}J_L$。故 (7) 及 $L\ge T$ 的正质量混合给
$$
        \frac{R^8}{g_R}\max_{cR\le |x|_\infty\le CR}
                         |\Delta_{\rm lat}^4G_{\rm lat}(x)|
                  \lesssim (R/D)^8 .
$$
对变体，采用[光滑源版本](biharmonic.md#在一条腿上独立取立方平均)。以 $g_R$ 定标后，格点双和中的误差是 $O_\varphi(R^{-\xi})$。精确部分把两个连续 $\Delta^2\varphi$ 换成格点 $R^4\Delta_{\rm lat}^2(\varphi(\cdot/R))$，总误差 $O_\varphi(R^{-2})$，这里测试和镜像相距固定正倍率。离散分部求和两次，把算子都移到精确核上，用刚得的四次差分界。因 $d=o(\log R)$ 两个额外误差均为 $o((R/D)^8)$。这给出所需第三项，节点判据完成证明。

## 对已有二点例子的含义

[上下指数分离的例子](../../os/mixture.md)和[只有局域纪录的例子](../spectrum/mixture.md)的格点核都属于 (1)。前者的上指数为二，已超出原有的[上指数 $5/3$ 界](../../large-charge/conedrop.md)。后者在节点处满足 (2)，上指数恰为 $3/2$，仍未排除。本判据主要限制两者之间的台阶形状。例如取
$$
          S_j=2^{j^2},\qquad
          \mu(\{S_j\})=c\,S_j^{a-2},\qquad 3/2<a<5/3
$$
且无其它质量。(3) 给 $X_{S_j}\asymp S_j^a$，节点下增长成立，平台长度 $\log_2(D/S_j)=(1-a/2)(2j+1)+O(1)$ 发散。其普通二点上指数满足原先 $5/3$ 的限制，但不能是 W 下本模型的实际磁二点。
