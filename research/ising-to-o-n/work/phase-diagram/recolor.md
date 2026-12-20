# Q1　有序相中弱场开链的指数长度律

固定有限 $N\ge3$，偶环面边长 $n$，体积 $V=n^3$，场沿 $X$ 轴。按[正场配对](infinite.md#一加场再撤场)取图，$J$ 为场腿数，$K$ 为格边副本总数，$\ell_P$ 为每条场腿间开链 $P$ 的格边步数，允许零步。考虑任意序列
$$
       \beta_n\longrightarrow\beta>0,\qquad
       h=h_n\downarrow0,\qquad hV\longrightarrow\infty .
$$
假定 $m=m_*(\beta)>0$。对沿 $X$ 轴的最大磁化纯态 $\nu$ 及任一横轴 $Y$，记
$$
 c=3\beta\,\nu(Y_0Y_{e_1}),\qquad
 d=3\beta\,\nu(X_0X_{e_1}-Y_0Y_{e_1}),\qquad
                  \rho=2d/m .
$$
由[两种长度式 (2)](loop.md)，$0<\rho\le6\beta m$。本文证明随机测度的收敛
$$
 \boxed{\quad
       \frac{2}{hV}\sum_{P\ {\rm open}}\delta_{h\ell_P}
       \ \xrightarrow{\ \mathbb P\ }\ 
            m\,\frac1\rho e^{-x/\rho}\,\mathbf1_{x\ge0}\,dx .
       \quad}                                                       \tag{1}
$$
对任意固定有界连续测试函数或半直线指标，偏离极限固定正量的概率至多为 $e^{-c_1 hV}$，$c_1>0$ 可依赖测试函数、误差和极限温度。对连续且至多多项式增长的测试函数，积分在 $L^1$ 中收敛。若按 $J$ 给全图乘权，再从场腿中均匀选一枚，记此律为 $\mathbb P^\circ$，$\ell$ 为选中的链长，则
$$
                 h\ell/\rho\ \Longrightarrow\ {\rm Exp}(1)
                   \quad\text{且各阶矩收敛}.                       \tag{2}
$$
这里 $M_n=\langle X_0\rangle$，$B_n(e_1)=\langle X_0X_{e_1}-Y_0Y_{e_1}\rangle$，均用正场。平均链长为 $6\beta_n B_n(e_1)/(h M_n)$，见[单链计数式 (3)](../periodic-threshold/chain.md)。

## 一　小场的压强与图的总量

以下每点压强的基准 $p_n^0$ 都取 $\beta_n$ 的零场值。若在零场指数中加 $h\sum_x F_n(\tau_x s)$，其中 $F_n$ 是实的固定有限支撑函数且一致收敛到连续函数 $F$，则
$$
 \limsup_n (p_n^F-p_n^0)/h \le
                     \max_{|e|=1}\nu_e(F),                         \tag{3}
$$
$\nu_e$ 为磁化沿 $e$ 的纯态。事实上凸性给上界为扰动后 $F_n$ 的期望，任一极限都是原温度零场平移不变 Gibbs 态，用[球面分类](../continuity/sphere.md)即可。

对 $F=X_0$ 有极限 $m$。为给下界，固定 $v>0$，最终 $v/V<h$，以从零到 $v/V$ 的割线估计，得
$$
 \liminf_n (p_n^X-p_n^0)/h
 \ \ge\ v^{-1}\log\int_{S^{N-1}} e^{vm e_X}\,d\sigma(e).
$$
这里 $e_X$ 为方向 $e$ 的纵分量，$\sigma$ 是球面概率，使用了[整盒磁化式 (4)](loop.md)。送 $v\to\infty$ 即可。因此 $M_n\to m$，正场局部律趋于 $\nu$，只需 $hV\to\infty$。同理将 $h$ 换成 $h e^v$，得到
$$
     \lim_n (hV)^{-1}\log\mathbb E e^{vJ}=m(e^v-1).
$$
从而 $J/(hV)$ 指数集中于 $m$，且有一致的任意固定阶矩界。下文“指数集中”均指 (1) 后的速率。

令 $K_{\rm cl}$ 为所有闭环的总长度。则
$$
                     K_{\rm cl}/(NV)\ \text{指数集中于 }c .         \tag{4}
$$
确实，给闭环独立均匀染色，开链全染 $X$，$Y$ 色副本数 $K_Y$ 的条件期望为 $K_{\rm cl}/N$。将 $Y$ 轴边强乘 $e^{v h}$，由 Jensen 及 (3)，
$$
 \limsup_n\frac1{hV}\log\mathbb E e^{v h K_{\rm cl}/N}
 \le\limsup_n\frac1{hV}\log\mathbb E e^{v h K_Y}
 \le\max_{|e|=1}\{m(e_X-1)+v(c+d e_Y^2)\}.
$$
由 $e_X\le1-e_Y^2/2$，当 $v\le m/(2d)$ 右端等于 $v c$。取正负小 $v$ 作 Chernoff 估计即得 (4)。

## 二　实横场和虚横场

固定 $s\ge0$，记 $q=e^{-s h}$。把 $Y$ 轴格边耦合从 $\beta_n$ 改成 $\beta_n q$，场从 $h X$ 改为
$$
                     h(X+\sqrt t\,Y),\qquad -1<t<1 ,
$$
其中负 $t$ 时 $\sqrt t=\mathrm i\sqrt{-t}$。所得配分除以原正场配分记作 $R_n(t)$，依赖 $s$。配对展开逐条分量收缩给
$$
 R_n(t)=\mathbb E\left[
  \prod_{L\ {\rm closed}}\frac{N-1+q^{\ell_L}}{N}
  \prod_{P\ {\rm open}}(1+t q^{\ell_P})\right]>0 .                \tag{5}
$$
每个闭环取矩阵乘积的迹再除以 $N$。每条开链两端是同一向量，相乘不取复共轭。所有级数在有限图绝对收敛。特别在负 $t$ 仍可对右边的每个因子取实对数。

关键是同一条一次函数在 $t$ 的正负两侧都给上界
$$
 \limsup_n \frac{\log R_n(t)}{h V}
       \le -s c+\frac{m^2}{2(m+2sd)}\,t.                          \tag{6}
$$
对 $t\ge0$，由 (3) 及原场压强极限，上界为
$$
 -s c+\max_{-1\le y\le1}
  \big\{m(\sqrt{1-y^2}-1+\sqrt t\,y)-s d y^2\big\}.
$$
这是因为任意纯态的 $Y$ 轴最近邻二点乘 $3\beta$ 为 $c+d e_Y^2$。用 $\sqrt{1-y^2}\le1-y^2/2$ 并完成平方，得 (6)。

对 $t=-u^2<0$，用一个作用于全体自旋的复旋转
$$
     X\longmapsto A X-\mathrm i B Y,\qquad
     Y\longmapsto \mathrm i B X+A Y,\qquad
       B=\frac{m u}{m+2sd},\quad A=\sqrt{1+B^2}.
$$
原点积保持不变。此替换不改变积分，因为以转角为变量的有限图积分是整函数，在实轴上常值。取模后，齐次场实部成为 $h(A-uB)X$，耦合改变量取实部后成为
$$
     \beta_n(q-1)\sum_{\langle i,j\rangle}(A^2Y_iY_j-B^2X_iX_j).
$$
由 (3)，扣除原场，所得上界在 $e$ 沿正 $X$ 时达到，因为 $A-uB>0$，$e_Y^2$ 的系数非正而 $e_X^2$ 的系数非负。故上界为
$$
 -s c+m(A-uB-1)+s d B^2
    \le -s c-\frac{m^2 u^2}{2(m+2sd)} .
$$
这里用了 $A\le1+B^2/2$。这就证明了负侧的 (6)。

## 三　由两侧上界确定经验分布

令 $D_n(s)=(hV)^{-1}\sum_P e^{-s h\ell_P}$，$D(s)=m/[2(1+\rho s)]$。对 $|t|\le1/2$，(5) 中方括号内的对数除以 $hV$ 至少为
$$
           -s\frac{K_{\rm cl}}{NV}+tD_n(s)-C t^2\frac{J}{hV}.
                                                                    \tag{7}
$$
第一项是对每个闭环取颜色平均后用 Jensen，第二、三项用 $\log(1+x)\ge x-Cx^2$。若 $D_n(s)\ge D(s)+\epsilon$，取很小的固定 $t>0$，若 $D_n(s)\le D(s)-\epsilon$，取很小的固定 $t<0$。两种情形均可使 (7) 在
$$
     J/(hV)\le m+1,\qquad K_{\rm cl}/(NV)\le c+\delta
$$
上至少为 $-sc+tD(s)+|t|\epsilon/2$，这里先取 $|t|$ 再取 $\delta$ 足够小。由 (5)、(6) 得到这两个偏差事件与上面限制的交集都指数小。限制的例外概率已由第一节处理。故 $D_n(s)$ 指数集中于 $D(s)$。

左侧随机测度的 Laplace 变换恰为 $2D_n(s)$，极限为 $m/(1+\rho s)$。只取非负整数 $s$ 已足够。将 $x$ 变成 $e^{-x}\in[0,1]$，用多项式逼近连续函数，误差乘总质量由第一节控制。极限在零点没有原子，可在零点附近截断，回到原半轴上的任意有界连续测试。半直线指标同样可用连续上下界夹住。每个固定误差只需有限多个指数集中界，故保留所述速率。一致可积性来自总质量 $J/(hV)$，得到有界测试的 $L^1$ 收敛。

## 四　条件于已走路径的尾界

设 $\mu_n$ 是 (1) 左侧测度。由每条链有两个端点，
$$
               \mathbb E\mu_n(f)=M_n\,\mathbb E^\circ f(h\ell) .    \tag{8}
$$
对 $h\ell$ 有一致的小正指数矩界。为此只指定从所选场腿出发的格点序列前缀，当前位置为 $i$，尚未决定在这里结束或继续。把前缀每次已用配对及当前位置接下来要用的一个配对计入 $v_x$。逐点将球面维数改为 $N+2v_x$，仍只在前 $N$ 个分量作用及沿 $X$ 加场，记此图的单点磁化为 $m_j^{[v]}$。则
$$
  \Pr^\circ(\text{在此结束}\mid\text{前缀})
    =\frac{h}{h+\beta_n\sum_{j\sim i}m_j^{[v]}}
    \ \ge\ \frac{h}{h+6\beta_n}.                                   \tag{9}
$$
确实，沿前缀逐步选副本抵消各边阶乘，起点选腿抵消相应的场阶乘。抽去 $v_x$ 个配对后，球面分母分解为 $D_N(v_x)D_{N+2v_x}(n_x-v_x)$，见[闭环记号](loop.md)。直接结束再抽一枚场腿，余下权是 $h$ 乘改维配分。继续至 $j$ 时再抽一枚格边副本，在 $j$ 留下自由的 $X$ 标签，余下权为 $\beta_n m_j^{[v]}$ 乘同一配分。两种情况下前缀的公因子完全相同，且含重访、立即返回和零步链。配对展开给 $m_j^{[v]}\ge0$，单位长度给上界一。于是
$$
     \Pr^\circ(\ell\ge l)\le
                       \left(\frac{6\beta_n}{6\beta_n+h}\right)^l .
$$
由 (8) 截断可将 (1) 的 $L^1$ 结论推广到任意固定多项式增长，(2) 同时成立。

上述论证允许 $\beta_n$ 变动。在任意固定有序紧区间，$m,c,d$ 连续且 $m,d$ 有正下界，由子列紧性得到 (1)、(2) 的一致收敛。没有给出随 $m$ 消失仍一致的相对误差。将 (2) 用到假想的有序分支右端时，要先在分支内取极限。
