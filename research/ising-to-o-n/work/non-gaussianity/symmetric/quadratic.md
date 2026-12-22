# 平衡纵场在二次报告中的信息

**研究推导，待复核。** 取[快纪录及空带](intersection.md#记号与结论)中的 $N=3,4$。写 $f$ 为已带格点归一因子的实非负窗，$\langle X_f^2\rangle=1$。任意正交分块 $A,B$ 两块各一或二维，令 $P$ 投到 $A$，$p=\dim A/N$，$S=P-pI_N$。取单位颜色 $n$，满足 $|Pn|^2=p$。令 $\mathbb E_t$ 为乘 $\exp(t n\cdot s_f)$ 后的归一均值，
$$
    q_i=s_i^{\mathsf T}S s_i,\qquad
    O_i=\sqrt{\tau/Y_R}\,q_i+Z_i,\qquad i\in I,
$$
$Z_i$ 为独立于自旋的独立标准正态。报告剂量 $\tau>0$ 任意，磁场 $0\le t\le t_0$，$t_0$ 固定。下述估计不要求 W。

## 二阶上界

平衡使 $n^{\mathsf T} S n=0$，绕 $n$ 的内部旋转给 $\mathbb E_t q_i=0$。有
$$
 \boxed{\begin{aligned}
   \sum_{i,j\in I}(\partial_t\mathbb E_t q_iq_j)^2
                              &\le C_{t_0} t^2 Y_R^2 ,\\
   \sup_{\deg L\le 2,\ \operatorname{Var}_t L(O)>0}
    \frac{|\operatorname{Cov}_t(n\cdot s_f,L(O))|^2}
         {\operatorname{Var}_t L(O)}
                              &\le C_{t_0} t^2\tau^2 .
 \end{aligned}}                                                      \tag{1}
$$
第二式的线性投影恒为零。写二次系数为对称矩阵 $U$，分子中的协方差就是 $(\tau/Y_R)\sum U_{ij}\partial_t\mathbb E_t q_iq_j$，固定测试作微分。条件于自旋后保留高斯二次齐次混沌，分母至少为 $2\sum U_{ij}^2$，所以只需第一式。若 $N=4$，整幅 $q$ 在场下仍关于同时取反对称，因可用保持 $n$ 的正交变换交换两块。因此二次上界还适用于总次数三。

## 带场的两枚标记

令 $u,v,w$ 为正交单位色，$D_i=(u\cdot s_i)^2-(v\cdot s_i)^2$。写 $Z(t)=\langle e^{t u\cdot s_f}\rangle$，并记
$$
    P_{ij}(t)=\langle D_iD_j e^{t u\cdot s_f}\rangle,\qquad
    Q_{ij}(t)=\langle D_iD_j e^{t w\cdot s_f}\rangle,\qquad
    E_{ij}(t)=P_{ij}(t)-Q_{ij}(t).
$$
则 $P_{ij}(t)-Z(t)\langle D_iD_j\rangle$ 和 $Z(t)\langle D_iD_j\rangle-Q_{ij}(t)$ 在 $t$ 的幂级数系数都非负。第二式和[三色比较](initial.md#平面和第三色的相反符号)同理，第一式还有一个角度平均的细节。给定 $u,v$ 平面各点平方振幅，在该平面 $D_i D_j$ 与 $(u\cdot s_f)^{2k}$ 的协方差非负，因为两者都是实余弦字符的非负线性组合。两者的角平均随各平面振幅递增，故振幅 FKG 给无条件结论。

按[含场试验](../longitudinal/cloud.md#含场的试验)用 $Z(t)$ 的实源级数抽取偶数个同向磁端和全部普通开链，写 $\mathbb E_t^{\rm ch}$ 为其归一概率下的均值，$T_i$ 现在是全部开链在 $i$ 的总时间。在 $i\ne j$ 时，
$$
  E_{ij}(t)=Z(t)\,\mathbb E_t^{\rm ch} T_i T_j .
$$
这是[对称矩阵切口](../tensor/cut.md#原格点恒等式)的直接应用。两枚都留在余图时两种磁色的贡献相同。只留一枚时余图给零。两枚落在开链上时，对 $u$ 色无论同链或异链都给时间的乘积，$w$ 色全无。对平衡张量 $S$，若分别落在不同开链上，因 $n^{\mathsf T}S n=0$ 贡献为零。因此
$$
  Z(t)\,\mathbb E_t q_i q_j
     =\tfrac12\operatorname{tr}(S^2) Q_{ij}(t)
             +|Sn|^2 Z(t)\,\mathbb E_t^{\rm ch}
                                \sum_\gamma T_i^\gamma T_j^\gamma .
                                                                    \tag{2}
$$
真空项的因子按无迹实二次型的迹配对计算。特别是
$Z(t)(\mathbb E_t q_i q_j-\mathbb E_0 q_i q_j)$ 的各阶系数绝对值以 $C E_{ij}(t)$ 的对应系数上控。各项均是偶次，常数项为零。在 $[0,t_0]$ 求导，用 $Z(t)\ge1$ 及 $Z,Z'$ 在紧集一致有界，故
$$
       |\partial_t\mathbb E_t q_iq_j|
                             \lesssim_{t_0} t E_{ij}(t_0+1).         \tag{3}
$$

## 时间二矩的带场版

这里 $t$ 固定。在[相遇二矩](intersection.md)证明中，以 $E_{ij}(t)$ 替代 $M_{ij}$。在半径 $r\le c_\delta R$ 的壳上，读数 $D_iD_j$ 仍取中心化，外磁窗改用
$e^{t u\cdot s_f}-e^{t w\cdot s_f}$，其二范数一致有界，故相同的 $(r/R)^{1/2} B(r)^2$ 上界成立。对 $r\asymp R$ 直接用空带。把 $D_iD_j$ 在一张与磁窗分隔的坐标面反射，该面距 $I$ 至少 $cR$。四枚反射标签两两距离至少 $c'R$，故[分离多点](../twoplane/envelope.md#分离多点)给反射范数 $O(b_R^2)$。

在边长 $O(r)$ 的子盒与 $I$ 的交 $U$，仍有
$$
     \mathbb E_t^{\rm ch} T_U\lesssim_t r^3 b_R,\qquad
     \mathbb E_t^{\rm ch} T_U^m\lesssim_{m,t} (r^3 B(r))^m .
$$
第一式中 $\mathbb E_t^{\rm ch} T_i=\langle D_i e^{t u\cdot s_f}\rangle/Z(t)$，用[平面两腿的实源上界](../twoplane/quiet.md#有报告处保留同一枚协方差)及零场一访。高次只需先用互异点，重复处由 $T_i\le1$ 归纳。把全部标记放在开链上的项，仍由
$\langle e^{t u\cdot s_f}\prod D_{i_k}\rangle/Z(t)$ 上控。余图中所有 $D$ 字矩非负。对互异点求和可放宽到 $\langle e^{t u\cdot s_f}(\sum_U D_i)^m\rangle/Z(t)$，重复点字矩由平面余弦展开非负。再用 Cauchy 及[二荷矩 (1)](../../large-charge/tensorhardy.md#结论)，因 $\sum_{Q_{Cr}} K\lesssim r^3 B(r)^2$，得所需界。由[壳求和](intersection.md#二阶矩的幂尾)得
$\sum_{i\ne j} E_{ij}(t)^2\lesssim_t Y_R^2$，亦有相同幂尾。

## 同点项

固定一阶 $2k$ 的非负场展开。在带该组磁端的图上取轴 $n$，单点 $(n\cdot s_i)^2$ 按开链时间表写成
$$
                  T_i+(1-T_i)B,\qquad
                     B\sim\operatorname{Beta}(1/2,(N-1)/2).
$$
确实实色配对中开链的全部份额归入 $n$，余图的单点方向仍均匀，见[圈的独立染色](../amplitude/sparse.md#给定无色圈的独立染色)及[整条链的振幅读数](../amplitude/carry.md#先给普通链指定一个未观测的颜色)。这里只需要该阶倾斜下的单点边缘。给定该点的纵向坐标，余下坐标在正交球面上均匀，故 $q_i^2$ 对此点剩余方向的平均是纵向坐标平方的次数至多二多项式，系数一致有界。将 $T_i$ 置零造成的平均差至多 $C T_i$。故 $Z(t)(\mathbb E_t q_i^2-\mathbb E_0 q_i^2)$ 逐项绝对值受 $C Z(t)\mathbb E_t^{\rm ch} T_i$ 支配。同 (3) 的求导给 $|\partial_t\mathbb E_t q_i^2|\lesssim_{t_0} t b_R$。对角平方和至多 $C_{t_0} t^2Y_R$。这就证明了 (1)。
