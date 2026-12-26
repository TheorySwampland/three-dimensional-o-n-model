# 在平滑窗的位置空间只用一种报告

**研究推导，待复核。** 对[前后尺度的折扣](discount.md)，把整数格的样条表改为一枚平滑磁窗在所有平移位置的白噪声报告。分辨率指信号的平滑长度。每单位体积的信号平方积分有界，后续可在原格局部试验中用固定有限个读数逼近。这里给出格距比较所需的距离、任意宽度的方差比和加噪降级，不用已有的格距收敛速率。

## 固定平滑窗

在三维最近邻零场自由 XY 的 $\beta_\chi$，取非负径向 $C_c^\infty$ 窗 $\psi$，积分一，在零附近严格正，支于单位球。记 $\psi_t(x)=t^{-3}\psi(x/t)$，$g_{t,u}(x)=\psi_t(x-u)$。取定标窗
$$
             \varphi=\psi*\psi_{1/2},\qquad
         c_L=\Big\|\int \varphi(x)s_{\lfloor Lx\rfloor}^{\,1}dx\Big\|_2,
           \qquad \Psi_L(x)=s_{\lfloor Lx\rfloor}/c_L .
$$
$L\ge1$ 可为实数，$c_L$ 与[立方体格胞标准差](jump.md#格胞及表径)在同尺度可比。取 $Y_i=\operatorname{law}(\Psi_{2^i})$。固定伸缩不动场 $P$，维数 $\Delta\in(1/2,1)$，同样归一。对场 $S$ 的报告读数写为
$$
         dY(u)=S(g_{1,u})\,du+dW(u),\qquad u\in[-m,m)^3 ,           \tag{1}
$$
两色均用独立标准白噪声。记其律为 $\mathcal P_m(S)$，令
$$
  D_i=\sup_{m\ge1,\ m\in\mathbb N}m^{-a}
              H(\mathcal P_m(Y_i),\mathcal P_m(P)),\qquad
  H_i=\max(q^i,\ \sup_{j\ge0}q^{|j-i|}D_j)
$$
其中 $a>0,\ 0<q<1$。对任意固定 $m$，信号在位置空间 $L^2$ 中有全部固定阶矩。其位移二阶模至多为位移的常数倍，由固定窗导数及[正窗 Wick 界](../../os/field.md)得到。分片平均到宽 $l$ 的小立方体，原报告和投影后另补独立白噪声的 Hellinger 距离至多 $C m^{3/2}l$，先固定信号用高斯公式即可。故定标后的弱收敛给 (1) 的总变差收敛，先取有限秩再送 $l\to0$。距离在场律上连续。

取 $L=2^j$。读 (1) 的 $\psi_{1/2}$、$\psi_2$ 两个位置窗，信号恰为 $\Psi_L(\varphi)$ 和 $\Psi_L(\varphi_2)$，其中 $\varphi_2=\psi_2*\psi$。扣除噪声方差，按四阶矩及 Hellinger，
$$
      \left|\log(c_{2L}/c_L)+\Delta\log2\right|\le C_a D_j .        \tag{2}
$$
两个伸缩不动场若在所有盒中的报告同律，则 (2) 的方差读数决定同一维数，去噪给出平滑信号同律。整体缩小到任意二进宽度后用近似恒等卷积，得到原场同律。这给[共同开片](discount.md#两端及每一个中间时刻)所用的度量。若 $D_{j+k}\to0$ 对所有固定整数 $k$ 成立，则 $Y_j\to P$，同样先用 (2)，再将每一个固定的更细宽度按 (1) 去噪。由此在[折扣覆盖](discount.md#折扣对几何的作用)的区间中，各略短区间内的尺度都趋于 $P$，不要求这些格距是纪录半径。

## 任意中间宽度

设 $D=H_i\to0$，$\epsilon^K\asymp D$，$K$ 固定充分大。用 $L=2^{i-k}$，$\epsilon=2^{-k}$，作为下文的原格基本宽度。$|k|$ 及涉及的其它对数倍率均至多为固定倍的 $\log(1/D)$。给任意小的 $\zeta>0$，取 $q$ 充分近一。对所有有关的二进数 $v$ 有
$$
      D_{i-k+\log_2 v}\le D\epsilon^{-\zeta},\qquad
             |v^\Delta c_{vL}/c_L-1|\le D\epsilon^{-\zeta} ,         \tag{3}
$$
因为 (2) 的望远镜和只损一个对数或几何级数，取 $q$ 时可再留出任意小正幂。原格最小宽度可大于 $\epsilon^{-1}$ 的任意预定幂。任意实宽度 $w$ 都可先与最近的二进宽度比较，故支于 $O(w)$ 盒内、模至多 $C w^{-3}$ 的测试 $g$ 均有
$$
         \|\Psi_L(g)\|_r+\|\Phi_P(g)\|_r
                              \le C'\sqrt r\,w^{-\Delta},\quad r\ge2.        \tag{4}
$$
原格用同色磁矩取绝对窗，再以邻近二进宽度的立方和上盖。此处 $\Phi_P$ 是按 $P$ 取样的场。

记 $\alpha=3/2-\Delta$。考虑位置区域 $B$ 直径至多 $m w$，可测宽度 $t(u)\in[w,mw]$，其中 $1\le m\le M^{C_*}$，$M\asymp\epsilon^{-\kappa}$。在 $S=\Psi_L,\Phi_P$ 上分别观测
$$
               dY_t(u)=t(u)^{-\alpha} S(g_{t(u),u})\,du+dW(u),
                                    \qquad u\in B .
$$
$C_*$ 固定，$w$ 及倒数在上述倍率区间内。则两表满足
$$
        \boxed{\qquad
           H\big(\mathcal P_{B,t}(\Psi_L),\mathcal P_{B,t}(\Phi_P)\big)
                          \le D\epsilon^{-\zeta}.
          \qquad}                                                 \tag{5}
$$
参数取法为先取 $K,a,\zeta$，再取 $\kappa$ 及下面的 $\delta$ 充分小，最后取折扣近一。(3) 可以使用任意更小的 $\zeta$。

事实上取二进 $v\in[w\epsilon^\delta/2,w\epsilon^\delta]$。将 (1) 在 $vL$ 下作单位变换到 $L$ 的坐标，$L^2$ 等距变换后的噪声仍为标准白噪声。基场信号为 $v^{-\alpha}\Phi_P(g_{v,x})$，原格为相应表达式乘 $v^{-\Delta} c_L/c_{vL}$。源表区域只须包含 $B$ 扩大 $O(mw)$ 后的范围。取其上盖立方体，若中心任意则先用最近整格平移，再按稍大立方体取上盖。两份源表的 Hellinger 距离至多
$$
                     C_a (1+mw/v)^a D_{i-k+\log_2 v}.
$$

取整数 $J$ 使 $\delta J>4K$。令 $P_J$ 为 $\int e^{z\cdot x}\psi(x)\,dx$ 在零点的倒数 Taylor 多项式，取至 $J-1$ 阶。对每个 $u\in B$ 令
$$
       h_u=P_J(v\partial)g_{t(u),u},\qquad
       |h_u|\le C_J t(u)^{-3}\mathbf1_{\{|x-u|\le t(u)\}}.
$$
先对固定 $u$ 的窗变量求导，不对宽度函数求导。由卷积及 Taylor，
$$
       \|h_u*\psi_v-g_{t(u),u}\|_\infty
                   \le C_J t(u)^{-3}(v/t(u))^J ,
$$
支撑半径至多 $2t(u)$。从源表到目标表用核 $T(u,x)=(v/t(u))^\alpha h_u(x)$。行绝对积分至多 $C_J(v/w)^\alpha$，列也有同阶上界，将 $t(u)$ 分在 $[2^j w,2^{j+1}w)$ 上，按支撑体积及 $2^{-j\alpha}$ 求和即可。因此 $\|T\|<1$，可补协方差 $I-TT^*$ 的独立高斯。由 (4)，两侧再生误差的信号平方积分开方至多 $C_J m^{3/2}(v/w)^J$，原格另付 $C m^{3/2}|v^{-\Delta} c_L/c_{vL}-1|$。取 $\delta a,\kappa C_*(a+2)$ 均充分小于 $\zeta$ 即得 (5)。

相同证明给出 (3) 的第二式对**实数** $v$ 亦成立。对一枚 $\varphi_w$ 的标量报告使用刚才的再生，目标行改成 $v^\alpha w^\Delta P_J(v\partial)\varphi_w$，其中 $v$ 是上述更小二进宽度。行的二阶范数至多 $C_J(v/w)^\alpha$，所以能在一枚标准高斯下实现。扣噪声后用四阶矩读方差，得到 $|w^\Delta c_{wL}/c_L-1|\le D\epsilon^{-\zeta}$。这个论证只用二进版的 (3)，没有预先用未知的非整数倍率速率。

## 固定表和可数性

固定场的有限响应如[格移平均](shift.md#选表和结论)。可将余弦选为 $\Phi(\psi*f)$ 的余弦，$f$ 取紧支光滑向量窗的可数稠密菜单。确实先在一张共同细格宽度下用 $\psi_{2^{-j}}*f$ 逼近给出满秩的有限组窗，再整体放大。将定标平方窗换入也不损失秩。所有这些读数在 (1) 上都有固定有限的去噪表示。一次反向伸缩后的读数在 $Y_{i-1}$ 的 (1) 中作同样表示，归一化修正用 (2) 即可。因此这一种报告可用于[前后折扣的选择](discount.md)，只待证明该文 (2) 的相对误差。
