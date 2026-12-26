# 只在有界二阶导数的光滑族上排除负部集中

**条件定理，研究推导待复核。** 在[有限圆包络](envelope.md)中，怎样只要求光滑读数而不在折点处求导？以下先把二阶导数很大的区域放进一张可变参考圆，再作有限个完整圆的光滑下包络。只需光滑剖面的一阶响应是有限测度，且在**固定二阶导数界**下其负部在短角区间上一致趋零。不需要对任意折线定义熵，不要求混合差延续到相触，也不要求响应有连续密度。仍须取得这份读数及其同实际模误差的比较。

## 条件

在未来光锥上把半径倒数的一半记为 $\ell>0$，$y=\log\ell$，角变量为 $\theta\in S^1$。固定 $0<\kappa<1/10$，给所有 $\|y'\|_\infty<\kappa$ 的实光滑剖面一份实读数 $F(y)$。考虑下列假设。

* $F$ 在常数平移、旋转和[局部 Lorentz 作用](contact.md#假设)下不变。对非负光滑改动 $a,b$，其支撑有正间隔时，
  $$
         F(y+a)-F(y)\ge F(y+a+b)-F(y+b) .                         \tag{1}
  $$
  所有比较只在涉及的剖面都属于定义域时要求。
* 沿光滑路径 $y_t$ 有
  $$
              \frac{d}{dt} F(y_t)=\int\dot y_t\,d\mu_{y_t}           \tag{2}
  $$
  其中 $\mu_y$ 是有限实符号测度。记 $\mu_y^-$ 为 Jordan 分解中的负部。
* 有下述均匀无集中条件，其中 $I$ 取圆周区间，$|I|$ 为弧长，
  $$
     \omega(d)=
       \sup_{\substack{\|y'\|_\infty\le\kappa/2,\ \|y''\|_\infty\le10^6\\
                        |I|\le d}}
                      \mu_y^-(I)
                    \ \longrightarrow\ 0\quad (d\downarrow0).     \tag{3}
  $$
  常数取大仅为固定一个数。对小区间的界由有限覆盖也给这族测度的负部总质量上界。未要求任何趋零速率。

**结论。** 存在 $\epsilon>0$ 仅依赖 $\kappa$，使任何光滑 $\|y'\|_\infty<\epsilon$ 都有
$$
                       F(y)=F(0),\qquad\mu_y=0 .                   \tag{4}
$$
结论中二阶及更高导数可以任意大。

## 重合区间与参考系

由 (2) 及尺度不变，$\mu_y(S^1)=0$。$\mu_0$ 旋转不变，故为零。若 $z\le v$ 且在开集 $G$ 中重合，则 (1) 对紧支在 $G$ 中的非负方向求导，给
$$
                         \mu_z|_G\ge\mu_v|_G.                       \tag{5}
$$
每个允许的坐标变换 $g$ 把 $y$ 变成 $y^g$，约定 $y^g(g\theta)=y(\theta)+\log g'(\theta)$。微分不变式得到 $\mu_{y^g}=g_*\mu_y$。因而可以沿逐点不减、在 $G$ 上不变的一族剖面作比较，每一步变换到共同的允许参考系。

以后用到的路径均为
$$
       L_t=m_t+r_t>0,\qquad
       m_t=1+tB(1-\cos\theta),\qquad 0\le t\le1,\quad B\ge0,
$$
这里 $L_t$ 是逆剖面，实际作用在 $\log L_t$。以 $h_t$ 表将 $\log m_t$ 拉平成常数的圆周变换，取 $h_t(0)=0$。则
$$
    h_t'=\lambda_t/m_t,\qquad
    \lambda_t=\sqrt{1+2tB},\qquad
    (\log L_t)^{h_t}=
             \log(L_t/m_t)\circ h_t^{-1}+\log\lambda_t .
$$
设 $|r_t|\le m_t/2$，直接微分给
$$
  \|((\log L_t)^{h_t})'\|_\infty
    \le \frac2{\lambda_t}
       \left(\|r_t'\|_\infty+
                    \left\|r_t m_t'/m_t\right\|_\infty\right)
    \le 8\|r_t'\|_\infty/\lambda_t+2|r_t(0)|.                     \tag{6}
$$
末步用 $d|\sin\theta|\le 2(1-\cos\theta)$，$d$ 为到零的弧长，及 $|m_t'|/m_t\le\lambda_t$。当右端至多 $\kappa/2$，可取有限剖分，在上一个 $h_t$ 中先比较相邻两份，再用近恒等的小推进走到下一张参考系。固定每条路径后才取剖分，不需对 $B$ 一致控制步数。由 (5) 得始端测度在 $G$ 上不小于末端合法坐标中测度的拉回。以下若始端已经用另一张参考圆，先作相应的坐标变换。

## 局部放大曲率

有 $\epsilon_0>0$ 仅依赖 $\kappa$，使下式成立。若 $\|y'\|_\infty\le\epsilon_0$，取
$$
       B\ge 10(1+\|y''\|_\infty),\qquad
       \gamma=10^{-6}\kappa,\qquad r=\gamma/\sqrt B .
$$
则每个长至多 $r$ 的区间都有
$$
                    \mu_y^-(I)\le\omega(2\sqrt B\, |I|).            \tag{7}
$$

把区间中心移到零，常数平移使 $y(0)=0$。写 $l=e^y$，便有 $\|l'\|_\infty\le 2\epsilon_0$，$\|l''\|_\infty\le B$。取 $\epsilon_0\le\gamma/100$。令 $\chi$ 为 $[0,1]$ 值光滑截断，$d\le r$ 时为一，$d\ge2r$ 时为零，前两阶导数的上界分别取 $100/r,100/r^2$。这样的截断可由稍窄的分段线性过渡作平滑卷积取得。设
$$
       V=m_1+\chi(l-m_1),\qquad L_t=(1-t)l+tV.
$$
$d\ge r$ 时 $B(1-\cos\theta)\ge 2\epsilon_0d$，故 $V\ge l$，且两者在 $I$ 的邻域相等。注意 $V$ 的原始对数斜率可能很大。

记 $R=\chi(l-m_1)$，在其支撑上 $|l-m_1|\le3\gamma^2$，$|(l-m_1)'|\le3\gamma\sqrt B$，从而
$$
     \|R\|_\infty\le3\gamma^2,\qquad
     \|R'\|_\infty\le305\gamma\sqrt B,\qquad
     \|R''\|_\infty\le 1000 B .
$$
现在 $r_t=(1-t)(l-1)+tR$，(6) 一致小于 $\kappa/2$。在末端参考系中，二阶导数为
$$
     \frac{m_1^2}{\lambda_1^2}(\log(V/m_1))''
       +\frac{m_1m_1'}{\lambda_1^2}(\log(V/m_1))'
$$
再复合 $h_1^{-1}$。它在 $R$ 的支撑外为零。支撑上 $1\le m_1\le2$、$|m_1'|\le2\gamma\sqrt B$、$|m_1''|\le B$、$V\ge1/2$，代入上界得绝对值小于 $10^6$。由 (5) 的分步比较，$\mu_y^-(I)$ 至多是该末端读数负部在 $h_1(I)$ 上的质量。像区间长至多 $2\sqrt B\, |I|$，即得 (7)。特别地，对于 $\|y''\|_\infty$ 有任意固定上界的这些小斜率剖面，负部总质量都有共同上界。

## 一张光滑下包络

取 $\|y'\|_\infty<\epsilon$，$\epsilon$ 比 $\epsilon_0$ 充分小，作常数平移使 $y(0)=0$，仍记 $l=e^y$。取 $B$ 充分大，仅依赖这份 $y$。
对 $N$ 个等距的 $\theta_i$，置
$$
     L_i(\theta)=l(\theta_i)+l'(\theta_i)\sin(\theta-\theta_i)
                            +B(1-\cos(\theta-\theta_i)).
$$
这是正仿射剖面。由 Taylor 估计，若 $d_i$ 是相应弧长距离，则 $c_B d_i^2\le L_i-l\le C_B d_i^2$。故 $P=\min_iL_i$ 满足
$$
         0\le P-l\le C_B/N^2,\qquad
         \|P'\|_\infty\le2\epsilon+C_B/N .
$$
此处看各开段导数。每个有效的 $L_i$ 距其中心至多 $C_B/N$。任意不同的 $L_i,L_j$ 在两个中心处的次序相反，故 $L_i-L_j$ 的零点均为简单零点。

取独立同分布的中心化变量 $\xi_i$，具有支在 $(-1,1)$ 内的光滑密度，以
$$
                 P_\delta=\mathbb E\min_i(L_i+\delta\xi_i)
$$
作确定的光滑近似。由凹性 $P-\delta\le P_\delta\le P$。在某一支比其余各支低超过 $2\delta$ 的开集 $G_i$ 上，$P_\delta=L_i$。剩余坏区间只须用固定 $N$ 下有限个长 $O_N(\delta)$ 的区间覆盖，因所有两两交点都是简单的。由角度取导或有限维卷积，
$$
   \|P_\delta'\|_\infty\le2\epsilon+C_B/N+C_B\sqrt\delta,\qquad
   \|P_\delta''\|_\infty\le C_{B,N}/\delta .
$$
首式中只会用到 $L_i-l\le C_B/N^2+2\delta$ 的支。第二式中有限维取小函数是 Lipschitz，卷积的二阶导数只付一份密度导数的 $L^1$ 范数。

## 两条路径和同一组好区间

考虑 $b=1$ 或 $b=l$，各取
$$
     W_s=(1-s)b+sP_\delta,\qquad Z_{i,s}=(1-s)b+s L_i,
                       \qquad 0\le s\le1 .
$$
固定 $B$ 后令 $N$ 充分大，再对固定 $N$ 取 $\delta$ 充分小。$\log W_s$ 的斜率至多 $\epsilon_0$，二阶导数至多 $C_{B,N}/\delta$。故由 (7)，其负部在坏区间的质量之和为
$$
             \mu_{\log W_s}^-\left(S^1\setminus\bigcup_iG_i\right)
                   \le C_N\omega(C_{B,N}\sqrt\delta)=o_N(1),       \tag{8}
$$
对 $s$ 一致。这里及下文 $o_N(1)$ 指固定 $N$，先送 $\delta\downarrow0$。

在好区间 $G_i$ 上，$W_s$ 与 $Z_{i,s}$ 相等，别处前者不大于后者。沿 $L_t=(1-t)W_s+t Z_{i,s}$ 用 (6)，将角度原点换成 $\theta_i$ 并将其中的 $B$ 换成 $sB$。余项为
$$
 (1-t)(W_s-1)+t\left((1-s)(b-1)
     +s[l(\theta_i)-1+l'(\theta_i)\sin(\theta-\theta_i)]\right).
$$
其绝对值及一阶导数有 $C\epsilon$ 上界，只须 $N$ 充分大。因而全程使用允许的坐标，并可要求末端斜率仍至多 $\epsilon_0$。

* 对 $b=1$，末端在新坐标中为对数仿射剖面，测度为零。确实对数仿射的系数经 Lorentz 变换后仍为正时间向量。去掉常数后写作 $\log(1+a\cos\theta)$，沿零到 $a$ 的参数路径最大斜率只增不减，从常数出发分有限次小推进即可。故 (5) 给 $\mu_{\log W_s}|_{G_i}\ge0$。
* 对 $b=l$，末端坐标中的二阶导数有仅依赖 $B,y$ 的界。因为 $Z_{i,s}$ 和所用变换只涉及固定光滑函数以及一组紧参数，不涉及 $P_\delta$。由 (7) 的总质量结论和 (5)，$\mu_{\log W_s}^-(G_i)\le C_{B,y}$。此项对 $N$ 一致。

合并 (8)，再用测度总质量为零，得到两条路径上的全变差估计
$$
     \|\mu_{\log W_s}\|_{\mathrm{TV}}\le
     \begin{cases}
           o_N(1), & b=1,\\
           C_{B,y} N+o_N(1), & b=l .
     \end{cases}
$$
沿第一条路径，$\partial_s\log W_s$ 一致有界。沿第二条，它至多 $C_B/N^2+C\delta$。因此由 (2) 和中值定理，
$$
 \begin{aligned}
      |F(\log P_\delta)-F(0)| &\le o_N(1),\\
      |F(\log P_\delta)-F(y)| &\le C_{B,y}/N+o_N(1).
 \end{aligned}
$$
先送 $\delta$ 再送 $N$，得到 $F(y)=F(0)$。在开邻域内求导即得 (4)。本论证没有给分段仿射的 $P$ 规定读数。对固定 $N$ 的第二份比较若只用 $W_s$ 的整体二阶导数界，会损失 $\delta$ 的负幂。改用同一批 $G_i$ 上各自的光滑比较，才可不指定 (3) 的速率。

[正间隔光滑读数到模排序](contact.md#可任意增大曲率的相切仿射上界)还需四模误差上界。这里的假设可只对尺度不变平均的读数使用。尚未在自由 XY 格点上证明 (1) 至 (3) 与实际模切分同时相容。
