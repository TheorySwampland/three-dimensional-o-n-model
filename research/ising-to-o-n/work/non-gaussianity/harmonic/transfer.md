# 周期边代价是各横动量下的转移谱总权

**研究推导，待复核。** [两端核的反射代价](../../embedding/association/port-rp.md)恰好给整张周期图上每个横动量的总谱权。由此，[坐标切片](../../phase-diagram/corner.md#一两个端点给出一条直线)中的逆磁谱扣去严格改进的 Laplace 项后仍然递增。以下还把精确代价与[法向导数](../../phase-diagram/normal.md#三由球面约束构造正交测试)直接比较。

## 结论

取零场最近邻单位球面模型，$N\ge2$，各边强度 $\beta>0$，三维偶周期立方体边长 $L\ge4$。记
$$
 S(k)=\sum_x e^{\mathrm i k\cdot x}\langle s_0\cdot s_x\rangle,\quad
 x_i=2-2\cos k_i,\qquad \ell(k)=\sum_i x_i.
$$
取一条边的点积一、二阶矩 $u,t$，令 $r$ 为只有这一条边时的点积期望。以 $b$ 记[精确边代价 (5)](../../embedding/association/port-rp.md#计算边代价)，各分量已求和。则
$$
 \boxed{\qquad
     0<b\le \min\left\{\frac1r-r,\ 
          \frac N\beta-\frac{2u^2}{Nu+2\beta t}\right\}.
       \qquad}                                                       \tag{1}
$$
按坐标比较，所有 $x_i(k)\ge x_i(k')$ 的频率对都满足
$$
 \boxed{\qquad
  S(k)^{-1}-S(k')^{-1}\ \ge\ \frac{\ell(k)-\ell(k')}{b}.
       \qquad}                                                       \tag{2}
$$
取 $k'=0$ 可保留零频质量。还有如下实空间推论。取 $0\le h\le1/b$，$a>0$，令 $P$ 是乘子 $S^{-1}$ 对应的矩阵，$\mathcal L$ 是乘子 $\ell$ 的正 Laplace 阵。对每条坐标轴及 $n\ne0\bmod L$，
$$
     (P-h\mathcal L)_{0,n e_i}\le0,\qquad
        [(aI+P-h\mathcal L)^{-1}]_{0,n e_i}\ge0 .                     \tag{3}
$$
这只断言轴上的符号。证明将保留固定的另外两个频率。

## 整层与单边

记 $K_0$ 为单球上核 $e^{\beta s\cdot t}$，$F_a$ 为乘 $s^a$，置
$$
 Q_a=[F_a,K_0],\quad R_a=[F_a,Q_a],\quad
 D_a=(Q_a K_0^{-1/2})(Q_a K_0^{-1/2})^*,\qquad
 E=\sum_a(R_a+D_a).
$$
下标 $a$ 在这里是分量。精确边代价为
$b=\langle E(s_0,s_{e_1})/K_0(s_0,s_{e_1})\rangle$。
用[球谐核的一致收敛](../../embedding/association/port-rp.md#核的收敛)，
$$
     R_a+D_a=K_0 F_a K_0^{-1} F_a K_0-F_a K_0 F_a .                  \tag{4}
$$
含逆的项取二次型意义，确实 $K_0^{-1/2}F_aK_0$ 由
$K_0^{1/2}F_a+K_0^{-1/2}Q_a$ 给出，为有界算子。单边每次球谐的特征值严格正。

取第一轴作时间。层转移为 $T=A K A$，$A$ 是乘上层内作用的半份指数，$K=K_0^{\otimes L^2}$。$T$ 是紧的严格正自伴算子，特征值为 $\lambda_j>0$，取实正交归一特征向量 $\phi_j$，$Z=\operatorname{tr} T^L$。固定横动量 $p$，令
$$
                M_a=L^{-1}\sum_{z}e^{\mathrm i p\cdot z} F_{a,z}
$$
为层上 Fourier 乘子，$F_{a,z}$ 是 $z$ 处乘 $s_z^a$。将横动量正负平均并展开时间 Fourier 和，[坐标切片 (2)](../../phase-diagram/corner.md#一两个端点给出一条直线)给
$$
 S(k_1,p)=c(p)\mathbf1_{x=0}
       +\sum_{\lambda_j\ne\lambda_m}\frac{w_{jm}}{x+d_{jm}},
 \quad
 x=2-2\cos k_1,\quad d_{jm}=\frac{\lambda_j}{\lambda_m}
                                      +\frac{\lambda_m}{\lambda_j}-2 ,
$$
$$
 w_{jm}=\frac{\lambda_j^L-\lambda_m^L}{2Z}
      \left(\frac{\lambda_j}{\lambda_m}-\frac{\lambda_m}{\lambda_j}\right)
             \sum_a |\langle\phi_m,M_a\phi_j\rangle|^2 .              \tag{5}
$$
所有权非负，$c(p)$ 只含等特征值。下面的恒等式给出无关横动量的总和
$$
                        \sum_{j,m} w_{jm}=b .                        \tag{6}
$$

对任意向量 $v$，
$$
       \|T^{-1/2}v\|^2=\|K^{-1/2}A^{-1}v\|^2
$$
允许无穷。确实左边等于 $\sup_y(2\operatorname{Re}\langle v,y\rangle-\langle y,Ty\rangle)$，以 $Ay$ 换元即得。由 (4) 和张量积可知 $K^{-1/2} M_a K$ 有界，故 $T^{-1/2}M_a T$ 也有界。于是交换两个指标并分别求和合法，(5) 的总和为
$$
 \frac1Z \sum_a\operatorname{tr}\left[
   T^{L-1}(T M_a^* T^{-1}M_a T-M_a^*T M_a)\right].
$$
有逆的一项中，抽出两端的 $A$，余下 $K M_a^* K^{-1}M_a K$。展开两个层和，不同点 $z,z'$ 给
$K F_{a,z} K^{-1}F_{a,z'}K=F_{a,z'} K F_{a,z}$，
正好与第二项交换两点后抵消。这里用了横动量正负平均。相同点则用 (4) 得 $E$ 在该点替换 $K_0$，其它点不变。乘回 $A$ 并取迹，即在每个时间切边作一次替换后按 $L^{-2}$ 平均，证明 (6)。由于 $S(\pi,p)>0$，也有 $b>0$。

## 谱的后果

在 $x>0$ 把 (5) 的和延为函数 $f(x)$。由 (6) 和 Cauchy，
$$
                  (1/f)'(x)\ge 1/b .
$$
在 $x=0$ 还有一项非负的 $c(p)$，只使逆变小。这就逐轴给出 (2)。

为证 (3)，先取有限个正权项，若 $c(p)>0$ 还添加 $c(p)\epsilon/(x+\epsilon)$。令有限所得之和为 $f_0$，总权为 $b_0$，以 $h_0=\min(h,1/b_0)$ 代替 $h$。有限的 $1/f_0$ 有分解
$$
            \frac1{f_0(x)}
            =\frac1{f_0(0)}+\frac{x}{b_0}+
                      \sum_j c_j\frac{x}{x+r_j},\quad c_j,r_j>0 .
$$
确实合并重极点后 $f_0$ 的零点在负实轴与极点交错，且零点处导数为负。减去 $h_0x$ 后右边仍有非负线性项。将 $x$ 换成一维周期 Laplace 阵，每个 $x/(x+r_j)$ 给非正的非对角元，因 $(x+r_j)^{-1}$ 可按邻接阵的非负级数展开。并可再减横动量的常数 $h_0\ell(0,p)$。取极限所得矩阵半正定，由 (2) 可知。因此加 $aI$ 后的逆逐项非负，只须用充分大常数倍的单位阵减该矩阵再展几何级数。对 $p$ 平均即得 (3)。

## 法向投影与全部谐波

(1) 第一界已在[球谐代价](../../embedding/association/port-rp.md#加权望远镜)证明。为同时得到第二界，用标准 $N$ 维高斯变量 $y$ 表示一条边。记
$$
     v_s(y)=e^{\sqrt\beta\, y\cdot s-\beta|s|^2+\beta/2},\qquad
   \dot v_{s,a}=\partial_{s^a}v_s \quad (|s|=1).
$$
先在环境空间求导。单位向量上 $\langle v_s,v_t\rangle=K_0(s,t)$，
$\langle\dot v_{s,a},v_t\rangle=-\beta Q_a(s,t)$。以 $\Pi$ 为所有单位 $s$ 的 $v_s$ 所张闭空间的正交投影。由 Gram 核分解，
$$
    \sum_a\langle(I-\Pi)\dot v_{s,a},(I-\Pi)\dot v_{t,a}\rangle
              =\beta N K_0(s,t)-\beta^2 E(s,t).                     \tag{7}
$$
确实不投影的混合二阶导给 $\beta N K_0-\beta^2\sum_a R_a$。投进 $\Pi$ 的部分把 $v_s$ 等距映到 $K_0^{1/2}(s,\cdot)$，投影导数的像为 $-\beta(Q_a K_0^{-1/2})(s,\cdot)$，由核的一致收敛逐点成立。

沿垂直第一轴的一对键镜面剖开周期图，各切边用上述独立高斯变量。记一半积分为 $F$，固定切边 $e$ 上把 $v_s$ 换成 $\dot v_{s,a}$ 得 $U_a$。以 $\Pi_e$ 表只对这一变量投影。两半复合即得
$$
       \sum_a\|(I-\Pi_e)U_a\|^2/Z=\beta N-\beta^2 b.
$$
令 $P_e=\Delta_{y_e}-\beta$，$A_a=\partial_{y_e^a}$。每个单位 $s$ 满足 $P_e v_s=0$，而 $P_e\dot v_{s,a}=2\sqrt\beta A_a v_s$。故 $W_a=P_e^* A_a F$ 正交于 $\Pi_e$ 的像，且
$$
        \langle W_a,U_a\rangle=2\sqrt\beta\|A_a F\|^2,\quad
       \|A_a F\|^2/Z=\beta u/N,\quad
       \|W_a\|^2/Z=(2N\beta u+4\beta^2 t)/N .
$$
后两式为[法向导数的正交测试](../../phase-diagram/normal.md#三由球面约束构造正交测试)，归一化因子在比中相消。按每个 $W_a$ 再投影并合计，得 $\beta N-\beta^2 b\ge 2\beta^2u^2/(Nu+2\beta t)$，证 (1)。

以[周期端点](lattice.md#结论)的归一化 $V=S/\alpha$，$\alpha=N/2$，式 (2) 使 $V^{-1}-\beta\mathcal L/2$ 在每个坐标上都严格递增，增加量至少为 $(\alpha/b-\beta/2)\Delta x_i$。这里 $b$ 仍是精确边代价。由 (1) 第一界和 $1/r-r<N/\beta$，该系数有体积一致的正下界。式 (3) 适用于这个差及其加质量的逆。
