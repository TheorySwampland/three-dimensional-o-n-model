# 小硬端第 $j$ 荷的指数恰由一个外壳余项决定

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[非零全格距极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。沿用[内端磁词的单向传递](light.md)的自由参考 $\nu_r$、真壳 $S_r$、预测 $P_r$、单位 $m_r$ 与硬端谐波 $\tau_j$。本页只取 $j=1,2$，置 $d_1=\Delta,\ d_2=D_2$。

## 一只自由盒的检验

固定整数 $B\ge2$，用半径 $s$ 的内硬端和半径 $r=Bs$ 的外壳，全图为自由 $Q_{4r}$。把 $Q_s$ 锁为一枚自由角 $\theta_A$ 后的律记为 $\nu_r^A$。在未锁图的壳边缘上读一份复密度
$$
         h_{s,r}=\frac{d E_{\nu_r^A}[e^{\mathrm i j\theta_A};S_r]}
                               {d(\nu_r|_{S_r})}.
$$
每次取一张有限表 $F_r^{(1)},\ldots,F_r^{(m)}$，各项为支在 $Q_r$ 的荷 $j$ [分离磁点词族](unit.md#磁词族与单位)。取 $M<\infty$。表和 $M$ 可依赖 $B$，先于 $s\to\infty$ 选定。定义
$$
 \begin{split}
 E_j(B)=\inf_{\text{表},M}\limsup_{s\to\infty}
         \inf_{\sum_i |c_i|\le M}
       \left\| h_{s,r}-\sum_i c_i P_r F_r^{(i)}
                                  \right\|_{L^1(\nu_r)} .
 \end{split}                                                        \tag{1}
$$
内层系数可依赖 $s$。要求有界是为避免先在每个原格取任意多腿的逼近。用带有界系数的有限张表一同代替单表不改变定义。也可以直接在 $S_r$ 上检验：
$$
 \boxed{\quad
 E_j(B)=\inf_{\text{表},\,\epsilon>0}\limsup_{s\to\infty}
     \sup_{\substack{|H|\le1,\ H\ \text{仅读}\ S_r\\
                     \max_i|E_{\nu_r}H F_r^{(i)}|\le\epsilon}}
             |E_{\nu_r^A}H e^{\mathrm i j\theta_A}| .
 \quad}                                                             \tag{2}
$$
$H$ 可限制为荷 $-j$。这只测一枚硬端以及对有限内磁词表几乎正交的外读数。没有对外读数作磁场可测性假设。

令 $\lambda_j$ 是对全部 $1\le s<R$ 有
$\tau_j(s,R)\le C_\sigma(s/R)^\sigma$ 的 $\sigma$ 的上确界。则
$$
 \boxed{\qquad
       \lambda_j=\min\left(d_j,\
                \limsup_{B\to\infty}\frac{-\log E_j(B)}{\log B}\right).
 \qquad}                                                            \tag{3}
$$
可把上极限改成下极限，零的负对数取 $+\infty$。更具体地，有固定常数 $C_0\ge1$，对任一 $0<\sigma<d_j$，
$$
      \lambda_j>\sigma
        \quad\Longleftrightarrow\quad
           \exists B\ge2:\ C_0(4B)^\sigma E_j(B)<1 .                \tag{4}
$$
因此只想检验 $\lambda_2>2\Delta$ 时，可以把 (4) 用在 $j=2,\sigma=2\Delta$，只问一次固定倍率。这是[硬端指数第一步](../smoothing/ladder.md#在同一张图用两枚普通荷)需要的数值区间。若 (4) 右侧在 $\sigma=d_j$ 也成立，还得到
$$
             \limsup_{s\to\infty}\tau_j(s,Ns)\le C N^{-d_j}
                     \qquad(N\ge2\ \text{整数}).                   \tag{5}
$$
这里 $C$ 与 $N$ 无关，顺序为每次先送 $s$，未断言 (5) 对一切随 $s$ 增长的倍率给出端点幂。本页没有核定 (4) 右侧对实际 XY 成立。

## 检验的对偶

对每个原格及固定表，(1) 的最内层由凸集分离等于
$$
     \sup_{|H|\le1}\left(
       |E_{\nu_r^A}H e^{\mathrm i j\theta_A}|
             -M\max_i |E_{\nu_r}H F_r^{(i)}|
                      \right).
$$
$H$ 读 $S_r$，荷投影不增上确界且保留全部积分。第一项至多一。取 $M\ge1/\epsilon$ 时，上确界可限于 (2) 的测试；反向对 (2) 的测试至多再付 $M\epsilon$。分别取极限与下确界，证得等式。尤其 (2) 若达不到某门槛，允许依格距选择的测试已经能在任意给定有限表之外看见这个差值。

## 把硬角留在真实壳上

在 $\nu_r$ 上先以正星形边连接 $Q_s$ 中各点与原点，强度 $L$，令 $D_L$ 为增权除以它在 $\nu_r$ 中的期望。于是 $P_r(D_L z_0^j)$ 在 $L\to\infty$ 时给 $h_{s,r}$，$z_x=e^{\mathrm i\theta_x}$。固定原格时这一步可在 $S_r$ 上一致取极限，因为有限图上的原密度正且连续，归一星形核是相对角的逼近恒等。按[共同转角 (2)](../wire.md#两张角表的共同转角)，
$$
                       m_r(h_{s,r})\le\tau_j(s,r).                 \tag{6}
$$
这里 $D_L$ 统一转动不变，$E_{\nu_r}D_L=1$。

对任意整数 $t\ge r$，有
$$
                     \tau_j(s,4t)\le C\,m_t(h_{s,r}).              \tag{7}
$$
具体在 $\nu_t$ 上保留刚才的 $D_L$，不作重新归一。再以另一组星形边连接 $S_{4t}$，增权 $D'$ 用 $\nu_t$ 归一，中心在 $y\in S_{4t}$。由 Ginibre，$E_{\nu_t}D_L\ge E_{\nu_r}D_L=1$，$E_{\nu_t}D_LD'\ge1$。分子
$E_{\nu_t}[D_L z_0^j D'\bar z_y^j]$ 可以先在 $S_r$ 预测内端，接着在 $S_t$ 预测内端和外端。外端条件均值的模至多 $E_{\nu_t}[D'\mid S_t]$，也就是单独加外侧星形边时 $S_t$ 的边缘密度比。按[自由角接线 (3)](../stress/hole.md#自由角的接线)，增长到硬接线时的对齐上界对所有强度有效，固定倍率的曲率由 H 上控。因此分子绝对值至多 $C m_t(P_r(D_L z_0^j))$。把两组强度都送至无穷，分子除分母趋于 (7) 左边。这个常数不依赖 $B$ 和 $t/r$。

## 首次用到磁词表以后直接传到底

记 $A(N)=\limsup_{s\to\infty}\tau_j(s,Ns)$，$A(1)=1$。由 (6) 有 $E_j(B)\le A(B)$。取 $e>E_j(B)$，选择 (1) 的一张固定表和 $M$ 使充分大 $s$ 时能写成
$$
               h_{s,r}=\sum_i c_i P_rF_r^{(i)} + U_s,\qquad
              \sum_i |c_i|\le M,\quad m_r(U_s)\le e .
$$
误差 $U_s$ 保留同一荷。取 $t=Nr$，$N\ge2$。在 (7) 右侧对误差用[带共同转角的 (1)](light.md#一道壳上的范数)，至多付 $C e\,\tau_j(r,Nr)$。对全部已经换成磁词的部分，一次用[单向传递 (4) 及其后的贴壳说明](light.md#多张表)，不再逐壳投影。由 $r=Bs\to\infty$ 得下式，$N=1$ 时直接由 $A(4B)\le1$ 增大第二项常数。
$$
             A(4BN)\le C_0 e\,A(N)+C_{\text{表},M}N^{-d_j}.        \tag{8}
$$
这里小系数的一项与表和 $M$ 无关。磁词项只在每个 $N$ 固定时传到格距上极限，传递常数则与 $N$ 无关。

若 $C_0(4B)^\sigma E_j(B)<1$ 且 $\sigma<d_j$，先把 $\sigma$ 增至仍小于 $d_j$ 的 $\sigma'$，再选 $e$ 充分接近 $E_j(B)$，使不等式对 $\sigma',e$ 仍成立。对 $N=(4B)^n$，将 (8) 乘 $(4BN)^{\sigma'}$，得到收缩递推，故 $A(N)\le C N^{-\sigma'}$。按[硬壳串联 (3)](../wire.md#两张角表的共同转角)的单调性，对所有整数 $N$ 都如此。若在 $\sigma=d_j$ 有严格不等式，直接取 $\sigma'=d_j$，仍然得到 (5)。

对于每个 $\sigma''<\sigma'$，可选一个充分大的固定 $N$，使 $A(N)<N^{-\sigma''}$，于是每个充分大的 $s$ 都有 $\tau_j(s,Ns)\le N^{-\sigma''}$。按串联逐段相乘，起始有限段和末尾不足一段的倍率至多损失固定常数。这给 $\lambda_j\ge\sigma'$。反向若 $\sigma<\lambda_j$，在 (6) 用任一介于其间的一致幂，(4) 右侧对全部充分大的 $B$ 成立。

最后由[硬端谐波的下界 (1)](../channel/mesoscopic.md#接线的二次谐波)，$\lambda_j\le d_j$。若 $\lambda_j<d_j$，令 $\sigma\downarrow\lambda_j$，(4) 给出每个 $B$ 上
$$
                      E_j(B)\ge C_0^{-1}(4B)^{-\lambda_j}.
$$
与 $E_j(B)\le A(B)$ 合用给 (3)。等于 $d_j$ 时只需后一个上界。特别，若有严格幂亏损，则在每个足够大的固定倍率上，无论先选哪张有限磁词表，总存在几乎消掉整张表的真壳读数，其对这枚硬角的响应仍有该亏损幂的下界。
