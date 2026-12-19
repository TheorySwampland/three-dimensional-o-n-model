# 固定比例自由盒中的单块弱边与真空二择一

取[单块增强](pair.md)的几何、亚临界极大长度 $n$ 和逆温度，写 $x=x_n$，$l=\lfloor n/2\rfloor$，$k=\lfloor l/2\rfloor$，假设 $x\to\infty$ 且 $d_l-d_n\ge c_*s_n$。固定充分大的整数 $K$，令 $H=K$，横截面为边长 $3Kn+2$ 的自由方块。记 $Z_{\rm f}(t)$ 为时间区间 $[0,t]$ 上没有外场、没有增边的普通自由柱配分，端层内横边取全强度。以下两个结论至少有一个沿子列成立。

1. 只在时间坐标 $0,k$ 上两个完全对齐的同形小矩形内增加弱边，普通自由柱时间区间取 $[-Hn,k+Hn]$。块边长为 $o(n)$，逐点新增总强度趋零。两组增边的混合对数增压趋于无穷。
2. 存在与 $n$ 无关的整数 $J\ge1$ 和常数 $c>0$，使
   $$
   \boxed{\quad
   \log\frac{Z_{\rm f}(2Hn+k)\, Z_{\rm f}(2Hn+k+2Jn)}
             {Z_{\rm f}(2Hn+k+Jn)^2}\ge c x .
   \quad}\tag{1}
   $$

两个读数都只在边长为 $O(n)$ 的有限自由盒上计算。第二项相当于在无场自由柱两端各添一段普通柱的混合对数增压，新增长度取固定倍数 $Jn$，无需预先知道体压强。未能单独排除第二项，因而第一项在此版本中是二择一的一个分支。

## 自由端的剩余量

沿用[正转移](pair.md#端角的正谱矩)的 $P,\psi$，最大特征值已归一为一，$\|\psi\|_2=1$。令 $b=\exp(U/2)$，$U$ 为一整层的横向指数，故两端用 $b$ 后各自的横向指数计全权。令 $g=P^{Hn} b$，置
$$
 C_0(d)=\log\frac{\langle g,P^d g\rangle}{\langle g,\psi\rangle^2}.
$$
这是非负、递减、凸的序列，且极限为零。把区间长度 $2Hn+d$ 的普通自由柱向两端各加长度 $s$ 的普通自由延伸，两个延伸的混合对数增压恰为
$$
 C_0(d)-2C_0(d+s)+C_0(d+2s).
$$
因为 $\log Z_{\rm f}(2Hn+d)$ 与 $C_0(d)$ 只差 $d$ 的仿射函数。把新增点先作孤立点，再逐边接入，两端增边的 Ginibre 比较适用。在原两端各加趋于无穷的同向场只会放大混合量的上界，具体用[两面不等式](../../../ising-i/dilute.md#两面及压强极限)的左半。其理由是左端固定后，左延伸积分与原内部图及右延伸无关，右端同理。故将左延伸换成固定左端、再将右延伸换成固定右端均不减。于是送 $s\to\infty$，由[任意背景下的两点界](../../../ising-ii/weak.md#任意背景下的两点界)以及[固定横截面的曲率比较](pair.md#用远距离压住角的矩母函数)，
$$
 0\le C_0(d)\le C(3Kn+2)^2s_{2Hn+d}
 \le C_K x\,\frac{n^2}{(2Hn+d)^2} .\tag{2}
$$
若 $C_0(k)/x$ 没有趋于零，取一列 $C_0(k)\ge c_1 x$，再取固定 $J$ 足够大使 $2 C_0(k+Jn)\le c_1 x/2$，便得 (1)。

## 保留真实自由端向量

固定 $0<\sigma<1/2$，$v=a_n^\sigma$。仍将边长 $Kn$ 的大方窗作 $r\times r$ 的近均分，$1\le r\le\sqrt n$。这一次在每个距离 $d\ge k$ 都使用有限自由柱 $[-Hn,d+Hn]$，令 $u_i=v\mathbf1_{C_i}$ 为一层内的第 $i$ 块场，$T_{ij}(d)$ 是两块的相对角曲率。

由[小块初始下界](pair.md#从不同位置取到大的端角二阶矩)，所选 $i,j$ 有 $T_{ij}(l)\ge c_K x/r^4$。置 $O_i=\exp(u_i\cdot X)$，$\eta_i=O_i g$。给 $O_j$ 的全部场腿转角 $z$ 后记 $\eta_j(z)$。将端角配分归一为
$$
 \widetilde G_{ij}(d,z)=
 \frac{\langle\eta_i,P^d\eta_j(z)\rangle}
      {\langle\eta_i,\psi\rangle\langle\eta_j,\psi\rangle}.
$$
在实角上先定义，复角取解析延拓。另记对角项 $\widetilde G_i=\widetilde G_{ii}$，其第 $q$ 个 Fourier 系数为 $\widetilde b_{i,q}(d)$。由于 $g$ 整体旋转不变，仍有[端角正谱矩 (4)–(5)](pair.md#端角的正谱矩)。特别地 $\widetilde b_{i,0}(d)\ge1$，因为首态投影的贡献为一。各 $d$ 上的相位比都是实际有限柱的相位比，分母与 $z$ 无关。

设 $h_i(d)=\langle\eta_i,P^d g\rangle/\langle g,P^d g\rangle$。它是有限柱只加第 $i$ 块场的配分比，随右延伸长度 $d$ 增加而不减，且
$$
 h_i(\infty)=\langle\eta_i,\psi\rangle/\langle g,\psi\rangle .
$$
记 $R_i(d)$ 为有限柱中在第 $i$ 块及其镜像各添一套强度 $v$ 星边、两星心均自由积分时的混合对数增压。角平均给
$$
 R_i(d)=\log\widetilde b_{i,0}(d)-C_0(d)+2\log\frac{h_i(\infty)}{h_i(d)}
 \ge\log\widetilde b_{i,0}(d)-C_0(d). \tag{3}
$$
这个比较是单向的，未假定两端混合增压随普通体积单调。

为处理 $i,j$ 不同的初始曲率，先在真实有限柱上使用镜面 Cauchy–Schwarz。将 $\widetilde G_{ij}$ 改以两个各自单独施场的有限柱期望归一，记为 $G_{ij}^{\rm f}$。两种归一化对角度的比值相同。由[端角实指数矩比较 (5)–(7)](pair.md#端角的正谱矩)，
$$
 c T_{ij}(l)\le\log G^{\rm f}_{ij}(l,-\mathrm i)
 \le\max_{a=i,j}\big[R_a(l)+C(1+T_{aa}(l))\big].
$$
若 $R_a(l)\ge c'_K x/r^4-C$，则由 (3) 的等式及 $h_a$ 不减、$\widetilde b_{a,0}$ 不增，$R_a(k)\ge R_a(l)-C_0(k)$。否则，取 $c'_K$ 足够小，对某个 $a$ 有 $T_{aa}(l)\ge c'_K x/r^4$。对这一对完全镜像的场，使用 $\widetilde G_a$ 和 $\widetilde b_{a,0}$ 代入[二进迭代 (13)](pair.md#二进迭代把十二次幂降到八次幂)。该迭代的左端下界只需 $\widetilde G_a(d,0)\ge1$，上界只需 $\widetilde b_{a,0}(d)\le\widetilde b_{a,0}(k)$，以及 $T_{aa}(d)\le(3Kn+2)^2s_d$，三者都成立。因此
$$
 \log\widetilde b_{a,0}(k)\ge c_K x/r^8-C_K .
$$
由 (3) 和[消去星心](pair.md#断开延伸与消去两个辅助点)的径向高斯积分，得到
$$
 \max_a E_{H}(C_a,k)
 \ge c_K x/r^8-C_K-C_0(k). \tag{4}
$$
每个 $E_H(C_a,k)$ 只在 $[-Hn,k+Hn]$ 的两面同一块内增强，全连接强度参数为 $A_0 a_n^{2\sigma/5}$。

若 $C_0(k)=o(x)$，选 $r\to\infty$ 充分慢，使 $r^8(1+C_0(k))=o(x)$。例如取 $\lfloor(x/(1+C_0(k)))^{1/16}\rfloor$ 即可。此时 (4) 发散，得到第一个分支。


## 不含首态的定量式

以 $W_J$ 表示 (1) 中的左侧。由 (2)，
$$
 C_0(k)=W_J+2C_0(k+Jn)-C_0(k+2Jn)
 \le W_J+C_K x/J^2 .
$$
令 $J=\lceil C'_K r^4\rceil$，取 $C'_K$ 充分大，则 (4) 给出
$$
 \boxed{\quad \max_a E_{H}(C_a,k)+W_J\ge c_K x/r^8-C_K.\quad}
$$
这个版本可对每个指定的 $r$ 直接使用。只有不带任何增边的普通自由柱长度可能随 $r$ 变长，弱增边读数始终保持外延 $Kn$。若临界曲率一致有界，(2) 和[有限窗口环带界](window.md#一个环带的代价)分别给出两个读数的一致上界。
