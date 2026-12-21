# 两层互信息、真空热迹和立方体的大绕数

固定三维零场最近邻球面铁磁，$N\ge2,\ \beta>0$。横截面为边长 $L$ 的正方形，周期侧边，面积 $A=L^2$。以 $T$ 表示层内作用各半的转移，真空首值 $\lambda_0$。记
$$
          H_L(a)=\log\operatorname{Tr}(T/\lambda_0)^a,\qquad
           D_N(a)=\begin{cases}1& N=2,\\ \log^2(2a)&N\ge3.\end{cases}
$$
以下为研究证明，待复核。

## 一　不需要控制绕数的热迹上界

对时间周期为偶数 $a$ 的原环面，取层 $0,a/2$，其全部自旋的互信息记为 $I_L(a)$。则
$$
 \boxed{\quad
           H_L(a)\le I_L(a)\le C_{\beta,N}\frac A a D_N(a) .
       \quad}                                                       \tag{1}
$$
对 $a\ge4$，$L\ge4$，无长宽比限制。第一项对任意有限横图也成立。$H_L(a)$ 的上界还适用于任意实数 $a\ge4$，只需改常数。

事实上两层联合律 $\gamma$ 相对两份层先验的密度为
$T^{a/2}(x,y)^2/\operatorname{Tr}T^a$，其中幂核逐点正，参看[两层亲和式](overlap.md#一个有限体积等式)。设两层共同边缘密度为 $p$。按 Jensen 和谱范数，
$$
 e^{-I_L(a)/2}
     \le \int\sqrt{d\gamma\,d(p\otimes p)}
      =\frac{\langle\sqrt p,T^{a/2}\sqrt p\rangle}
                       {\sqrt{\operatorname{Tr}T^a}}
      \le e^{-H_L(a)/2}.
$$
更精确地，用任意两概率的乘积替换 $p\otimes p$，亲和度的上确界正是右侧，取真空正首向量平方作两个密度即达。于是 $H_L(a)$ 也是联合律到乘积律最小的二分之一阶 Rényi 散度。

第二个不等式用[全分量联合律的乘积上界](../ising-ii/prism/joint.md#第一步投影)，将壳取为完整水平层。给出尺度细节。取 $w=\lfloor a/256\rfloor\ge2$，第零层的各级邻域是时间圆周距离至多 $jw$ 的层，$j=1,2,4,8,16,32,64$。第 $a/2$ 层在最外邻域以外。每级隔离面只有上下两层，点数 $2A$，相距至少 $c w$ 时角度的线性插值能量至多 $C_\beta A/w$，包括外层另一路绕回的情形。以下依次给出两步的代价。

* 对第一组 $N-3$ 个坐标，用该文 (2) 的两侧投影交比。混合导数界为 $C_\beta A\min(1/t,1/s,1/(wts))$，固定强场 $w^2$ 的误差为 $O_\beta(A/w)$。两次积分共付 $O_{\beta,N}(A\log^2(2w)/w)$。
* 对条件三分量的固定纬圈，照该文 (3) 在上述层邻域内作同一比较，删去外接时用中间距离至少 $c w$ 的两张隔离面，代价同阶。余下圆周角度按该文末一组坐标的自由图比较，代价 $O_\beta(A/w)$。$N=2$ 时只有此步。每侧区间的上下两个端面可接成同一个角，能量试验在这一对端面取相同值，余下两侧角之间用两段线性插值。

故两层联合律受某一乘积概率乘 $\exp(C A D_N(a)/a)$ 支配。实际边缘乘积最小化相对熵，得 (1)。$w<2$ 时由给定其余自旋后的单点密度界直接付 $C A$。实 $a$ 时把它降到最近的较小偶数，因 $H_L$ 不增。证明的第二个界原样允许任意自由或周期矩形截面，乃至任意横图，只要逐层相同、总邻强度一致有界，时间边强度相同。若横图仅为矩形，以下估计中的面积仍取实际面积。

记零场周期立方体每点压强为 $p_L$，体压强为 $p_\infty$。逐个方向将边长加倍，每个方向上的每点压强下降量在零和相应 $H(L)/(LA)$ 之间，见[沿层取迹](winding.md#热迹和压强)。求二进和得
$$
                   0\le p_L-p_\infty\le C D_N(L)/L^2 .             \tag{2}
$$
这尚未达到[平面量子块所需](../ising-ii/thermal.md#条件与结论)的 $O(L^{-3})$ 压强误差。XY 在零磁化区还有[小于二次的误差](onset.md#有限体积后果)。

## 二　立方体中单个绕数事件

在周期立方体取 $a=L$。给定任意 $d\ge1$ 个正交平面，$2d\le N$，按[圈的时间标签](charge-cycle.md#一时间切面的计数空间)记各自的有符号净绕数为 $\mathbf W$。这是**未加偏移、未定荷**的概率。给定整数 $q\ge1$，以下结论对两种概率都成立，
$$
    p=\Pr(\mathbf W=\mathbf q)\quad(\|\mathbf q\|_1=q),
          \qquad\text{或}\qquad p=\Pr(\|\mathbf W\|_1\ge q).
$$
记 $E_L(q)=\log(\lambda_0/\lambda_q)$ 为只指定第一平面荷 $q$ 的能量。对 $4\le b<L$，
$$
   (L-b)E_L(q)-H_L(b)+H_L(L)\ \le\ -\log p\
                          \le L E_L(q)+H_L(L).                       \tag{3}
$$
确实每个分荷在热迹中都正好对应其标签事件。按[荷合并](charge-sum.md#定理)，下界概率只保留指定分荷的首项，尾事件可任选一个恰好达到门槛的分荷。反向估计在事件内的所有谱项上用 $L-b$ 步扣去至少 $E_L(q)$ 的能量，余下 $b$ 步对全谱求和。

因此只要 $q^{3/2}/(L D_N(L))\to\infty$，就有
$$
 \boxed{\qquad
       -\log p=L E_L(q)+o\big(q^{3/2}+L E_L(q)\big).
       \qquad}                                                      \tag{4}
$$
可先取 $b$ 为 $L$ 的任一固定小比例再送该比例趋零，或取 $b\ge4$ 满足 $b=o(L),\ L^2 D_N(L)=o(b q^{3/2})$。同一证明在任意给定 $q$ 区间内一致，只需下端满足所说增长。对尾概率，若只要常数倍界亦可固定 $b=L/2$。

**非高斯性的一个充分条件。** 取固定的 $\beta_{\rm ord}$ 或 $\beta_*$，任意有限 $N\ge2$。只需在所有充分大的二次幂 $L$ 上证明
$$
           \boxed{\qquad
        \Pr\{|W_1|\ge\lceil L^{4/3}\rceil\}
                             \le\exp(-c L^2),\qquad c>0 ,
                 \qquad}                                           \tag{5}
$$
就有非高斯重构子列。也可以只对 $W_1=\lceil L^{4/3}\rceil$ 这个单原子证明同一上界。由 (3) 右侧及 (1)，任一上界都给 $E_L(\lceil L^{4/3}\rceil)\ge c' L$，足以应用[能量带 (3)](charge-band.md#结论)。反过来同一能量下界由 (3) 左侧给 (5)，允许换正常数。

更明确地，若每个方差规范的临界磁场极限都满足四点 Wick 等式，则对任意固定 $4/3\le\alpha<2$、$0<c<C$、$\epsilon>0$，在下密度至少为[能量带 (1)](charge-band.md#结论)中 $\sigma$ 的二进指标上，**所有**边长 $L$ 介于该二次幂及其两倍的周期立方体以及所有 $c L^\alpha\le q\le C L^\alpha$ 均满足
$$
                     \Pr(\mathbf W=\mathbf q)
                                  \ge e^{-\epsilon q^{3/2}}
                   \qquad(\|\mathbf q\|_1=q).
$$
直接在该文取 $\epsilon/2$，(1) 的费用一致可吸收。式 (5) 仍待证明。

## 三　无条件的另一侧

若 $\rho_*=0$，例如在两个临界端点，$N=2$ 或 $N\ge4$，则对 $d=1,2$ 及 $1\le q=o(L^2)$，
$$
        \boxed{\qquad
          \frac{-\log\Pr(\|\mathbf W\|_1\ge q)}{q^2/L}
                                      \longrightarrow+\infty .
                \qquad}                                             \tag{6}
$$
对 $d\ge3$ 另要求 $\liminf q/\sqrt L>0$。下面在 $q\gg\sqrt L$ 时用指数矩，在更小时保留零绕数质量。

取任意一个平面，令 $G_L(u)=L^{-3}\log\mathbb E\exp(L u W_1)$。由[条件圆周比较](density-energy.md#二与齐次磁场的联合凸性)，$G_L(2u)\ge4G_L(u)$，用 Jensen 对条件矩母函数取四次幂即可。$G_L$ 在紧集上一致趋于 $g$，将有偏移及无偏移热迹各留一步，余步用首值，误差 $O(1/L)$，再用[横向误差](charge-band.md#一从体压强到整段边际能量)。故沿任意 $u_L\to0,\ u_L>0$，将 $u_L$ 倍增到 $[s,2s]$ 得
$$
     \limsup_L G_L(u_L)/u_L^2
          \le\max_{s\le v\le2s} g(v)/v^2 .
$$
令 $s\downarrow0$，由[二次系数](pressure-reverse.md#定理)得右侧趋零。取 $u_L=Bq/L^2$，$B>0$ 任意固定，按分量及正负并集，
$$
      \Pr(\|\mathbf W\|_1\ge q)\le
                    2d\exp[-(B/d-o(1))q^2/L] .
$$
当 $q^2/L\to\infty$ 即得 (6)。同一倍增估计给 $\operatorname{Var}W_1=o(L)$，因为 $2G_L(u)/u^2$ 在零的极限为 $\operatorname{Var}W_1/L$，每个 $L$ 可先在此处作任意精度逼近。

若 $q/\sqrt L$ 有正下界且有界，按分量的 Chebyshev 直接给尾概率趋零。若 $q/\sqrt L\to0$，需要中心质量。记 $\phi(t)=\mathbb E\exp(\mathrm i\,t\cdot\mathbf W)$。它是各平面实转动的配分比，处处非负。由于 $\mathbb E\|\mathbf W\|_1^2=o(L)$，可取 $b_L\to\infty,\ b_L=o(\sqrt L)$，使 $\phi(t)\ge1/2$ 对 $|t|_\infty\le b_L/\sqrt L$ 成立。对正整数 $h=\lceil q/d\rceil$，对每个分量用宽度 $h$ 的三角窗，则
$$
 \Pr(\|\mathbf W\|_1<q)\ge
 \mathbb E\prod_{j=1}^d(1-|W_j|/h)_+
      \ \ge\ c_d\min(1,h b_L/\sqrt L)^d .                            \tag{7}
$$
第一步因 $d(h-1)<q$，第二步将非负 Fejér 核乘积的反演积分只限于 $|t|_\infty\le\min(1/h,b_L/\sqrt L)$，各核至少为 $c h$。

当 $d=1,2$ 且 $q/\sqrt L\to0$ 时，(7) 除以 $q^2/L$ 趋于无穷，用 $-\log(1-x)\ge x$ 即得 (6)。任意列可再分子列归入上述三种情形。对 $d\ge3$，(7) 对极小 $q$ 未给相同的结论。

特别取 $d=1,\ q=\lceil L^{4/3}\rceil$，在适用的端点与分量数下，无条件已知尾概率的负对数除以 $L^{5/3}$ 趋于无穷。(5) 需要同一负对数达到 $L^2$ 阶。这里没有用无速率小量补足这 $1/3$ 次幂。
