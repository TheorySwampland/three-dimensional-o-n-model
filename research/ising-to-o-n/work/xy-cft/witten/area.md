# 用双硬端、单硬端和普通腿的三项原格二点检验小硬端指数

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)与[标准柱曲率界 H](../../os/vector/twist.md)。沿用[硬端余项](quotient.md)的 $\tau_j(s,R)$、$\lambda_j$、$d_j$，$j=1,2$。本页把有外观测上确界的检验换成**单一反射面**上的面积，只留一枚普通同荷腿。一开始取任意整数倍率 $B\ge8$。全格期望写为 $E$。

## 三个实际数

取 $A=Q_s$，$y=2Bs e_1$，$A'=y+Q_s$。每座标出的盒都锁成一个自由角，各自的角记作 $\theta_A,\theta_{A'}$。$E^A$ 和 $E^{A,A'}$ 分别指只接第一座、两座都接的全格期望。定义正数
$$
   \begin{aligned}
      p&=E^{A,A'}e^{\mathrm i j(\theta_A-\theta_{A'})},&
      m&=E^A[e^{\mathrm i j\theta_A}\bar z_y^j],&
      g&=E[z_0^j\bar z_y^j] .
   \end{aligned}
$$
单硬端的普通腿在另一座盒的中心，但那里**不接线**。常数 $K$ 指两座盒同时接线的归一配分增量除以各自接线的两份增量之积。即以 $W_A,W_{A'}$ 表两组星形增权，各以对应盒心为根，取同时锁定极限
$$
                  K=\lim\frac{E W_A W_{A'}}{E W_A\,E W_{A'}} .
$$
这是[双模板记号](../report/wire.md#任意模板与两端接线)中的 $K$。有 $K\ge1$。定义
$$
   D_j(B)=\limsup_{s\to\infty}
                   \sqrt{Kp-\frac{m^2}{g}} .
$$
根内非负。实质上只用这三个二点加一次接线归一。下述指数结论还允许在定义中用 $[p-m^2/g]_+$ 替代根内表达式，见末节。

结论是
$$
 \boxed{\qquad
      \lambda_j=\min\left\{d_j,\
                 \limsup_{B\to\infty}\frac{-\log D_j(B)}{\log B}
                         \right\}.
 \qquad}                                                            \tag{1}
$$
可把上极限改为下极限，$-\log0=+\infty$。例如要检验 $\lambda_2>2\Delta$，只须沿一列 $B$ 在三项二点中取得
$[p-m^2/g]_+=O(B^{-4\Delta-\epsilon})$ 的格距上极限，某个 $\epsilon>0$。这里无须先将 $m$ 单独定标。此处未在实际原格上证明上述严格幂。

## 单镜余项

令 $u_j(r)^2=E[z_0^j\bar z_{re_1}^j]$。写 $U_L=W_A/E W_A$，$L$ 为星形边强度。把两类源置于 $Q_{2s}$ 中，
$$
        X_s=\lim_{L\to\infty} P_{2s}(U_L z_0^j),\qquad
        Y_s=z_0^j/u_j(s).
$$
内核和 $m_l$ 如[一道壳上的范数](light.md#一道壳上的范数)。$X_s$ 是壳读数，极限在每个原格上一致。按[自由角的接线 (3)](../stress/hole.md#自由角的接线)，$\|X_s\|_\infty\le C$。另据[本荷全正上界](../crown.md)，对所有 $l\ge2s$，
$$
                    \|P_l Y_s\|_\infty\le C u_j(l)/u_j(s).
                                                                     \tag{2}
$$
这里用第 $j$ 次谐波本身，$j=2$ 时也无须先点裂。

用 $(U,V)_h=E[U\overline{\vartheta_h V}]$ 记全格高度 $h$ 的镜面内积，$t_h$ 是相应半范数。把镜像两盒给定各自外壳后独立积分，得到
$$
      t_{Bs}(X_s)^2=Kp,\qquad
      (X_s,Y_s)_{Bs}=m/u_j(s),\qquad
      t_{Bs}(Y_s)^2=g/u_j(s)^2 .
$$
于是
$$
             \min_{c\in\mathbb C}t_{Bs}(X_s-cY_s)^2
                              =Kp-m^2/g\ge0 .                       \tag{3}
$$
对取最小值的 $c=c_{s,B}$，由 Cauchy 和 $u_j$ 的[正规变化](../channel/mesoscopic.md#接线的二次谐波)，
$$
          \limsup_s |c_{s,B}|\le C\limsup_s u_j(s)/u_j(2Bs)
                                           \le C' B^{d_j}.         \tag{4}
$$

## 一面控制全部更远的镜面

给定任意 $\eta>0$，令 $b=\lceil B^{1+\eta}\rceil$，$L_0>0$ 固定。有
$$
  \boxed{\quad
   \limsup_s m_{bs}(X_s-c_{s,B}Y_s)
          \le C_{\eta,L_0}\left(B^{-L_0}+D_j(B)\right).
   \quad}                                                           \tag{5}
$$
事实上在 (3) 中固定这一最优系数，置 $Z=X_s-c_{s,B}Y_s$。在 $\lceil Bs/2\rceil$ 处由[单向传递 (1)](light.md#一道壳上的范数)和 (2)、(4) 得
$$
                 \limsup_s m_{\lceil Bs/2\rceil}(Z)\le C .
$$
注意 $u_j(\lceil Bs/2\rceil)/u_j(s)$ 正好抵消 (4) 的增长。从此半径起用[单镜到真壳 (11)](../screen/crossbox.md#任意幂的传递)，取 $\alpha>L_0/\eta$。所有参与极大的镜面高度 $h\ge Bs$，按格点反射正性 $t_h(Z)\le t_{Bs}(Z)$，因为反射 Cauchy 给 $t_{h+1}^2\le t_h t_{h+2}$，固定原格的序列有界。起始项至多 $C_\alpha B^{-\eta\alpha}$，即得 (5)。由上取整造成半径不足二倍的有限多个 $B$ 可单独增大常数，后面只用充分大的 $B$。

## 回到接线指数

记 $A(N)=\limsup_s\tau_j(s,Ns)$，$A(1)=1$。首先
$$
                      D_j(B)\le C A(B).                            \tag{6}
$$
理由是把 $U_L z_0^j$ 先在 $S_{Bs}$ 上预测，按[共同转角](../wire.md#两张角表的共同转角)至多为 $\tau_j(s,Bs) P_{Bs}U_L$，后者的密度因子一致有界。镜像两盒的开内部不相交且没有跨边，条件于两壳后可以分别计算预测，所以这也上盖 $t_{Bs}(P_{2s}(U_L z_0^j))$。送锁角极限即证。

对 $t=Nbs$ 仍有 $\tau_j(s,4t)\le C m_t(X_s)$。证明沿用[两端星形边 (7)](quotient.md#把硬角留在真实壳上)。这里 $U_L$ 的分母用了全格期望。在 $\nu_t$ 上算 $E_{\nu_t}U_L$ 至少为固定正常数，因为星形增权非负、支在 $Q_s$，全格边缘由 $\nu_t$ 边缘的常数倍上盖。由 Ginibre 加外侧星形边的分母仍有此下界。给定 $S_{2s}$ 后内核相同，故其余步骤不变。

将 $X_s$ 写为 $Z+c_{s,B}Y_s$，对 $Z$ 用从 $bs$ 到 $Nbs$ 的带荷传递，对 $Y_s$ 直接用 (2)、(4)。取 $s\to\infty$ 的上极限得
$$
 A(4bN)\le C_{\eta,L_0}\big(B^{-L_0}+D_j(B)\big) A(N)
                              + C (B/b)^{d_j}N^{-d_j}.              \tag{7}
$$
设 (1) 右侧严格大于 $\sigma>0$。选 $\sigma'>\sigma$ 使沿任意大的一列 $B$ 有 $D_j(B)\le B^{-\sigma'}$。取 $\eta>0$ 足够小和 $L_0>\sigma'$，使 $(1+\eta)\sigma<\sigma'$。选择该列一个充分大的 $B$，(7) 中首项系数严格小于 $(4b)^{-\sigma}$。因 $\sigma<d_j$，[固定倍递推](quotient.md#首次用到磁词表以后直接传到底)给 $\lambda_j>\sigma$。反向由 (6) 及 $\lambda_j\le d_j$ 得到，且对下极限同样成立，故有 (1)。

## 不读接线归一

设 $\rho_k$ 是 $A,A'$ 两座小盒接线后的第 $k$ 次相对角谐波。把两内端预测到自己的半径 $Bs/2$ 的壳，两个预测的模各至多 $\tau_k(s,\lfloor Bs/2\rfloor)$，所以
$$
              \rho_k\le C B^{-2k\gamma}\quad(k=1,2)
$$
其中 $\gamma>1/2$ 来自[小接线严格幂](../smoothing/pin.md)，用了[谐波系数比](../../os/terminal.md#两个方向的比较)。$B$ 充分大时由[正交固定 (5)](../report/wire.md#正交固定只计二荷)有 $1\le K\le1+C\rho_2$。因 $p=\rho_j$，(3) 开方与改用正部 $[p-m^2/g]_+$ 开方之差至多
$$
                \sqrt{(K-1)p}\le C B^{-(2+j)\gamma}.
$$
$1/2<\Delta<D_2/2<3/4$ 使 $(2+j)\gamma>d_j$，故 (1) 在这一修改下不变。
