# 同图后臂的平方数阶矩与异点费用

**研究推导，待复核。** 在[两桥配分费用](../energy/cost.md)及[共同角图](../predict/cost.md)的有限图上，固定 $3\le N<\infty$，初始单位半径，度和边强有统一上界。均用 $z=s^1+\mathrm i s^2$，非负窗 $f$ 满足 $\langle |z_f|^2\rangle=1$。先证明任意固定条数前臂以后的矩界，再给两桥上的改进。无需四点 Wick 反设。

## 多个活动点上的矩

固定正整数 $l,n$ 和格点 $i_1,\ldots,i_l$，允许重复。用 $\Lambda$ 表 $l$ 条 $f\to i_a$ 的同图指定配对测度，未归一，含末停留，时间按[绝对时间 (4)](../../traceaxis/active.md#普通链的绝对时间)。给出这些前臂，$q=\mathbf1-T$ 是扣掉总时间的平方半径。在余图抽第一平面的平方振幅 $p$，取
$$
 d\Gamma=d\Lambda\,d\rho_q(p),\qquad
 D(p)=\prod_{a=1}^l p_{i_a},\qquad
 P=\Big(\prod_{a=1}^l z_{i_a}\Big)\bar z_f^{\,l} .
$$
记 $\widehat P(p)$ 为平方半径 $p$ 的条件角平均，$\langle P\rangle_q$ 为物理余图平均。读数均含实际半径。原图上记
$$
 F_{x,k}=\frac1{k!}\langle z_x^k\bar z_f^k\rangle,\qquad H_{xx}=2F_{x,2}.
$$
则
$$
 \boxed{\displaystyle
 \int \left(\frac{\langle P\rangle_q}{D(q)}\right)^{n^2}d\Lambda
 \le \int \left(\frac{\widehat P(p)}{D(p)}\right)^{n^2}d\Gamma
 \lesssim_{l,n}\prod_{a=1}^l F_{i_a,n+1}
 \le \prod_{a=1}^l (H_{i_a i_a}/2)^{(n+1)/2}.}                    \tag{1}
$$
常数也依赖分量数及度和边强的上界。首步是条件 Jensen 及 $p\le q$。在 $l=2,n=3$ 时，得到带逆端点半径的后两臂九阶矩。若 $H_{ii},H_{jj}$ 同阶，右边按其四次幂计。对 $l=1$，这是单桥后归一化响应 $G_q(i,f)/q_i$ 的一族高阶矩。

## 同一张角图上的递推

先固定 $p$。置 $T_k=\widehat{P^k}$，$T_0=1$，$v=\widehat{|z_f|^2}$。令 $U,V$ 各为有限个平面单项式的非负线性组合，由[两份角图的比较](../../slow/angle.md#有限图)得
$$
                (\widehat U\,\widehat V)^2
                       \le\widehat{UV}\,\widehat{U\bar V}.
$$
具体地，对每对整数荷 $a,b$ 取 $C(a)^2 C(b)^2\le C(a+b)C(a-b)$ 的平方根，乘该对的系数后求和并用 Cauchy。令 $U=P^k,V=P$，得
$$
       T_k^2 T_1^2\le T_{k+1}\widehat{P^{k-1}|P|^2}
            \lesssim_{k,l} T_{k+1} T_{k-1} D(p) v^l .               \tag{2}
$$
末步用 $|P|^2=D(p)|z_f|^{2l}$。在条件 XY 图上，对 $\widehat{\exp(\bar z_f+z_u)}$ 的正荷变量取同号偏导。已有 $(k-1)l$ 根点腿，再添加 $l$ 根窗腿时，每根的偏导比都至多为 $v$，见[同号源比较](../../reconnect/pin.md#钉点后的同号源)。总荷筛选带来的阶乘比为 $(kl)!/((k-1)l)!$，故得 (2)。

依次估计 $T_{k+1}/T_k$，它至少是 $T_k/T_{k-1}$ 乘 $c_{k,l}T_1^2/(D(p)v^l)$。相乘后得到
$$
  T_1^{n^2}\lesssim_{l,n} T_n D(p)^{n(n-1)/2}v^b
       \le \widehat{P^n|z_f|^{2b}},\qquad b=ln(n-1)/2 .             \tag{3}
$$
可先令所有耦合严格正、$p>0$，再取连续极限。末步舍去 $D(p)\le1$，每次乘 $v$ 用一次 XY 余弦 Ginibre。因为 $|z_f|^2$ 的各项与其共轭等权，和荷、差荷求和相同。此处在条件平均内完成合并，没有要求振幅间的正关联。

## 消去任意固定次数的逆端点因子

直接把 (3) 除以 $D(p)^{n^2}$ 会出现较大的逆幂。改为先对 $\Gamma$ 作变量代换。令 $S$ 为不同的活动点组成的集合，$m_x$ 为所有前臂在 $x$ 的停留数。在每个 $x\in S$ 上同时作
$$
             t'_{x,a}=t_{x,a}/2\quad(1\le a\le m_x),\qquad
             p'_x=(1+p_x)/2 .                                      \tag{4}
$$
其它变量不动。像集仍在可行域中，$q'_x-p'_x=(q_x-p_x)/2$。由[两块染色 (1)](../../traceaxis/color.md#一份公共的底层测度)，固定步列及两端以后，$\Gamma$ 的密度除去步权与常数正比于
$$
        Z_2(p) Z_{N-2}(q-p)\prod_x (q_x-p_x)^{(N-2)/2-1} .
$$
两方向配分在 (4) 下至多改变固定倍数，因为只改固定多颗星的有界作用。幂因子也只改固定倍数，包括 $N=3$。逆 Jacobian 为 $2^{|S|+\sum_{x\in S}m_x}$。

角图有向展开中，$Z_2(p)\widehat P(p)/D(p)$ 是 $p$ 的非负系数幂级数。每个点的正外腿都有一枚配平的负半腿或负外腿，因此即使 $f$ 在活动点取值或活动点重复，也有足够的幂。由 $p'\ge p$ 及 $p'_x\ge1/2$ 于 $S$，
$$
          \widehat P(p)/D(p)\lesssim_l \widehat P(p').
$$
所以 (1) 的中间积分至多为下式的常数倍，已在新变量中用 (3) 并放开像集限制，重新略去撇号，
$$
        \int 2^{\sum_{x\in S}m_x}\widehat{P^n|z_f|^{2b}}\,d\Gamma
        =\int 2^{\sum_{x\in S}m_x}\langle P^n|z_f|^{2b}\rangle_q\,d\Lambda .
                                                                    \tag{5}
$$

给每条前臂的点端正号、窗端负号。把接到 $S$ 的边强各乘二，每个不在末次停留的访问都由下一步的一份倍率二支付，末次至多 $l$ 次。把余图物理表也换到放大图，未归一分子只增，因为每个平衡荷表的边展开非负。在[实际时间密度](../../traceaxis/active.md#普通链的绝对时间)中，余图配分分母恰消去。放大前后原图真空配分可比。于是拼回全部前臂、放开配对，(5) 至多为放大图上
$$
        \left\langle \Big(\prod_{a=1}^l z_{i_a}^{n+1}\Big)
                         z_f^b \bar z_f^{\,l(n+1)+b}\right\rangle
                                                                    \tag{6}
$$
的常数倍。按[固定荷表的局部重数界](../../replica/through.md#两处剩余半径也可除去)逐边恢复原耦合，代价有界。现在在原图同号源上把正腿分成 $l$ 组各 $n+1$ 根点腿和 $b$ 组单根窗腿。每组窗腿的偏导为一。由同号偏导比较，(6) 受 $(l(n+1)+b)!\prod_a F_{i_a,n+1}$ 上控。连续加入同一点腿的偏导比不增，故 $F_{x,n+1}\le F_{x,2}^{(n+1)/2}$，证毕。

## 二荷费用的改进

现在 $l=2$，两活动点 $i\ne j$。沿用[物理图费用](../energy/cost.md#按两个活动点计费)的 $L_{ij},Q$ 和[共同角图费用](../predict/cost.md#联合法与比较律)的 $L^2_{ij},Q^*$。后者沿用其正边强下界。原图上写
$$
 H_{ij}=\langle z_i z_j\bar z_f^2\rangle,\qquad
 A=H_{ii}+H_{ij}+H_{jj},\quad B=\sqrt{H_{ii}H_{jj}},\quad
 K_k=\langle z_i^k\bar z_j^k\rangle .
$$
则
$$
 \boxed{\begin{aligned}
       \mathbb E_Q L_{ij} &\lesssim B^{4/9} A^{8/9} K_2^{22/27}K_3^{2/27}
                                                 &&(N=3,4),\\
       \mathbb E_{Q^*} L^2_{ij} &\lesssim B^{4/9} A^{8/9} K_2^{22/27}K_3^{2/27}
                                                 &&(N\ge3).
 \end{aligned}}                                                     \tag{7}
$$
在任一行用 $r$ 表当前图两端平方半径之积，$U_k$ 表当前图 $k$ 荷二点除以 $r^k$，$h$ 表当前图 $P$ 的期望除以二。相应测度 $\xi$ 为 $\Lambda$ 或 $\Gamma$。由上述两文的切口及直达线比较，左端受 $C\int h U_2\,d\xi$ 上控，且 $\int U_k\,d\xi\lesssim A K_k$ 于 $k=2,3$。在两种图上都有 $rU_2^{5/2}\lesssim U_3$，见[角荷比较 (5)](../response/all.md#两臂以后的二荷矩)。因 $r\le1$，
$$
 h U_2\lesssim [(h/r)^9]^{1/9} U_2^{22/27} U_3^{2/27}.
$$
用 Hölder 和 (1) 即证。实际可将 $B^{4/9}$ 换成 $(F_{i,4}F_{j,4})^{1/9}$，若四荷响应较弱，这个版本更好。

## 临界体窗的长距和

取[周期磁化率端点、选态及归一化](../README.md#阈值态与单位)，用固定非负非零光滑紧支窗在半径 $R$ 采样后按复二阶矩归一。设 $x=\limsup_R\log_R X_R$。对任一满足
$$
                  x<48/43,\qquad 81/43<\lambda<3-x
$$
的情形，在固定倍数盒 $Q_{CR}$ 内有 $A,B\lesssim_C R^{-\lambda}$，$K_k(i,j)\lesssim (1+|i-j|)^{-k\lambda}$，取热力学上极限后成立，见[体窗估计](../energy/cost.md#整条路径上的依概率估计)。以 $\mathcal L_{ij}$ 表 (7) 任一适用的期望，得到
$$
 \limsup_{\rm vol}\sum_{\substack{i,j\in Q_{CR}\\ s\le|i-j|<2s}}
    \mathcal L_{ij}
       \lesssim_C R^{3-4\lambda/3}s^{3-50\lambda/27} .               \tag{8}
$$
故只要
$$
        \max\left\{0,\frac{3-4\lambda/3}{50\lambda/27-3}\right\}<\theta<1,
$$
距离至少 $R^\theta$ 的盒内总费用趋零。确实总幂为 $4/3+50/27=86/27$，故上述区间非空。两种律忘掉振幅后的路径分布相同，沿用所引体窗估计的出盒界，先固定 $C$ 后送 $C\to\infty$，整条路径在这些距离上的费用依概率趋零。

这把从前四阶矩给出的 $x<21/19$ 扩到 $x<48/43$。仍未覆盖[访问集合的信息下界](../scales/interval.md#结论)所用的 $x>3/2$，也没有给出更短距离上扣掉可行性费用后的正增益估计。$N\ge5$ 时第二行依赖共同振幅，尚不能据此替代物理图上的第一行或忽略振幅传递的信息。
