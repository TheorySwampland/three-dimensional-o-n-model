# 纯接触的频率与连续普通尺度

**研究推导，待复核。** 沿用[跨距估计](relay.md#结论)的三维最近邻零场单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点和该温度的周期热力学极限。假设 W，即以自身方差定标的每个磁场子列极限都满足四点 Wick 式。用该页的 $X_r,g_r,b_r,a_r,q_r,x,p$。本文对数取底二，置
$$
  R_j=2^j,\quad U_j=\log X_{R_j},\quad
  Z_j=g_{R_j}/a_{R_j},\quad
  \gamma=\begin{cases}
     1&N=3,4,\\
     2&N\ge5 .
  \end{cases}
$$
$Z_j$ 一致有上界。沿 $Z_j\to0$ 的任何序列，方差单位的极限协方差都是纯接触。确实，距离至少 $R_j$ 的普通二点至多为 $g_{R_j}$，由[旋转及质量谱](../continuation/ising/plane.md#一个正窗排除混合质量)，极限的 Yukawa 部分只能为零。反向也成立，由[分离格差](../continuation/visits/lattice.md#分离处的格点差分)在穿孔空间给出的局部一致收敛。若只用纯接触推 $Z_j\to0$，对数凸性和轴值在正比例小盒上的比较也足够。因而任一固定整数 $k$ 都有
$$
      Z_j\to0\quad\Longrightarrow\quad
        Z_{j+k}\to0,\qquad U_{j+k}-U_j\to0 .
$$
这里原点的原子在所有固定倍率盒内都计入一次。

## 只计算接近纯接触的步数

取任意固定 $\eta>0$，置
$$
       B_\eta(i,n)=\#\{i<j\le n: Z_j<\eta\}.
$$
给 $3/2<\rho<3$、$C_0,C_1$。若 $r=R_i\le s=R_n$ 满足
$b_l\le C_0(r/l)^\rho b_r$ 于 $1\le l\le r$ 及 $a_s\le C_1 g_s$，则
$$
  \boxed{\qquad
      \log(q_r/q_s)\le
       \gamma B_\eta(i,n)+\epsilon(n-i)+C_{\eta,\epsilon} .
         \qquad}                                                   \tag{1}
$$
$\epsilon>0$ 任取，常数也允许依赖两端参数。即使区间含很多固定长度的非普通段，这些段也可以不计费。

确实在[选步证明](relay.md#选步)中，把 $Z_j\ge\eta$ 的指标及两端全放进表内。取允许短步的上界 $M$。步数 $J\le 2(n-i)/M+2$，每个长度超过 $M$ 的步内除两头至多 $2m_0$ 个指标以外都满足 $Z_j<\eta$。由 W，小亏损条件在所有充分晚的短步上成立，所需门槛允许依赖 $\eta,M$。计作长步的首步及早期短步总共至多多付 $O_{\eta,M}(1)$ 个指标，故收费长度和至多为
$$
                B_\eta(i,n)+2m_0J+O_{\eta,M}(1).
$$
长步的系数在三、四分量用[一次行列式](minor.md#跨距)，其余用[两条轴](directed.md#长步的两条轴)。各步另付 $O_\eta(1)$，终点用[反射估计](directed.md#末端反射)。先给 $\eta,\epsilon$ 再取 $M$ 即得 (1)。

有一个直接的纪录用法。令
$$
                    V_j=U_j-\gamma B_\eta(0,j).
$$
若任意 $0<\sigma\le2$ 及某个二进 $s=R_n$ 满足
$$
         V_n-V_i\ge\sigma(n-i)-C\qquad(0\le i\le n),
$$
则对每个 $3-\sigma<\nu<3$ 有
$$
          \boxed{\qquad
              b_l\lesssim_{\eta,\nu,\sigma,C}
                         (s/l)^\nu b_s\quad(1\le l\le s).
          \qquad}                                                  \tag{2}
$$
事实上 $U_n-U_i\ge\sigma(n-i)-C$ 给外端普通磁条件，见[普通磁纪录](magnetic.md#只在取得二荷最大值处用内端条件)。取 $r=R_i$ 最大化 $r^\nu b_r$。若 $\nu\le3/2$，只在使用 (1) 的内端假设时把 $\rho$ 取成二。由 $g_r/g_s\lesssim(s/r)^3 2^{U_i-U_n}$ 及 (1) 有
$$
           b_r/b_s\lesssim_{\eta,\epsilon} 2^{(3-\sigma+\epsilon)(n-i)}.
$$
令 $\epsilon<\nu-3+\sigma$，再用最大性及轴值不增即可。特别 $\limsup V_n/n>3/2$ 时存在可积二荷纪录，不要求某个统一的 $Z_j$ 正下界。

## 上指数所需的纯接触质量

在任一 $U_n/n\to x$ 的序列上，取 $j=1,\ldots,n$ 的平移经验律极限，至少保留 $Z_j$ 和 $U_j-U_{j-1}$ 两列的全部固定位移。负指标任意补齐。记 $m$ 为所得不变律在 $Z_0=0$ 的质量。另记
$$
   \lambda=\lim_{k\to\infty}\frac1k\sup_{i\ge0}(U_{i+k}-U_i).
$$
由次可加性及[滑动红外](../../continuity/endpoint.md#方差单位和场)，$x\le\lambda\le2$。则
$$
   \boxed{\qquad
      (x-p)/\gamma\le m\le1-x/\lambda,\qquad
                       p\ge x-\gamma(1-x/\lambda).
         \qquad}                                                   \tag{3}
$$
例如 $\lambda=x$ 时无需排除纯接触即可得 $p=x$。若 $p<x$，则纯接触在每份达到磁上指数的经验极限里都占正质量。

为用 (1)，可先固定 $1<\ell<x$，以 $U_j-\ell j$ 在 $0\le j\le n$ 的最大点 $n'$ 换掉 $n$。由上指数定义，$n'/n\to1$，因为
$$
             (x-\ell-o(1))n\le U_{n'}-\ell n'
                              \le(x-\ell+o(1))n' .
$$
$x\ge p\ge9/8$ 见[二荷时间](../returnpath/midpoint.md#二荷时间)。这一步不改变经验极限，且 $R_{n'}$ 有普通磁条件。以 $r=1,s=R_{n'}$ 用 (1)，在 $Z_0$ 分布的连续点 $\eta>0$ 先令 $n\to\infty$，再令 $\epsilon,\eta\to0$，得 $x-p\le\gamma m$。另一方面在不变事件 $Z_0=0$ 上全部增量为零。在余集上，任意连续 $k$ 步的增量和至多是定义 $\lambda$ 时的上确界。用不变性对该事件的限制积分，再除以 $k$ 取极限，即得 $x\le(1-m)\lambda$。

若 $\lambda=2$，则对任意 $L$ 和任意给定精度，在任意晚处有连续 $L$ 个二进尺度，其各自的 $Z_j$ 和 $X_{2R_j}/X_{R_j}$ 同时任意接近牛顿核的对应值
$$
           Z_{\rm N}=\left(\int_{[-1,1]^3}|y|^{-1}dy\right)^{-1},
              \qquad 4 .
$$
确实用[单调振幅](slice.md#判据) $k_R\asymp X_R/R^2$，在实现 $\lambda=2$ 的长区间内，非负数 $\log(k_{R_j}/k_{R_{j+1}})$ 的平均趋零。去掉前部给定有限段仍如此。选出固定长度的一段使每项同时趋零，该页的小下降判据给出断言。这里只证明任意长的连续区间，未规定其相对起点的长度，也未保证它们是历史纪录。

## 两端回归指数的提升

在 (3) 的同一经验列上，可用[磁链的两端回归](tangent.md#第一种选择两端双向回归)，保留 $X_r/X_R\lesssim(r/R)^\ell$ 及二荷指数
$$
                  3-\ell+\gamma(1-\ell/2)<\nu<3
$$
的向内纪录。其中 $2\gamma/(2+\gamma)<\ell<x$ 固定。回归极限两端共同的盒和增长幂 $\beta$ 可以取到
$$
       \boxed{\qquad
          \beta\ \ge\ \ell+\frac{x-\ell}{1-m}
                \ \ge\ \ell+\frac{\gamma(x-\ell)}{\gamma-x+p} .
         \qquad}                                                   \tag{4}
$$
解释此式时 $\beta$ 表示回归核的增长幂，和逆温度无关。

确实把引文的纪录上升量 $h_j$、历史差 $D_j$ 和比值一同放入经验极限。$0\le h_j\le U_j-U_{j-1}$，纯接触事件上 $h_j$ 全为零，故在余集上的条件均值为 $(x-\ell)/(1-m)$。选该余集内 $h$ 均值至少为此数的遍历分量。用[普通磁纪录](magnetic.md#纪录转换)，在三、四分量时改用[一次损失的转换](minor.md#跨距)，即可按回归证明在 $h_0>0$ 的典型样本上读取两端增长，给出 (4)。这允许三、四分量的 $\ell$ 小于一，只需要 $\ell>0$ 排除所选纪录上的接触质量，并有 $\nu<3$ 以使用[磁链](../tensor/apply.md#结论)。

## 等号时连续多个真实纪录

若
$$
                   p=x-\gamma(1-x/2),
$$
则对每份上述经验极限，$m=1-x/2$，在纯接触以外的全部质量上只有牛顿协方差。取任意固定 $L$ 及足够小的固定容差 $\delta>0$。在达到上指数的任一序列上，满足下列条件的**起点**的极限比例为 $x/2$，
$$
   |Z_{j+k}-Z_{\rm N}|<\delta,\qquad
   |U_{j+k+1}-U_{j+k}-2|<\delta
                      \qquad (0\le k\le L).
$$
并且其中有正比例的起点 $R_j$ 可取为上述 $\ell$ 的历史纪录，比例下界只依赖 $\ell,x$，不依赖 $L$。若再要求
$$
     \left|U_{j+k}-U_j-2k\right|<\delta\qquad(0\le k\le L),
$$
同样成立。在这些起点后的整段上，每一个 $R_{j+k}$ 都满足
$$
      X_h/X_{R_{j+k}}\lesssim(h/R_{j+k})^\ell,\qquad
      b_h/b_{R_{j+k}}\lesssim(R_{j+k}/h)^\nu
            \qquad(1\le h\le R_{j+k})
$$
且常数与 $L$ 无关。

为证，(3) 先给 $m=1-x/2$。在余集上 $U_{j+1}-U_j$ 的均值为二，每个极限增量本身至多二，因为[质量谱表示](../continuation/ising/plane.md#一个正窗排除混合质量)中单位盒扩大两倍时，原点原子不变，各 Yukawa 分量增加不超过四倍，正质量者严格小于四倍。等号只能是纯牛顿核。故上述有限窗条件的边界为零测，极限比例即得。$h$ 的均值为 $x-\ell>0$ 且逐项有界，取 $h_j$ 大于某个固定正常数，其比例有固定正底。这些位置均为真纪录，且在极限律中均落在牛顿部分。沿任意子列再取经验极限，所述下界因而也适用于原序列的下极限。任取段内两处，新增条件用两次即给盒和比的指数二与统一常数，接起点以前的历史纪录便得普通磁比较，二荷比较再用纪录转换。

因此在 W 下，若 $N=3,4$ 且 $x=5/3$，或 $N\ge5$ 且 $x=7/4$，则 $p>3/2$ 或存在上述任意长的连续纪录区间。对[首层负矩](../schur/inverse.md#结论)所需的全尺度输入，仍须处理这些区间以下至格点之间可能出现的纯接触。
