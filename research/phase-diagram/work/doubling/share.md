# 固定一个振幅后的两份正响应

研究推导，待复核。取有限零场球面铁磁图，边强 $J_{ij}=\beta w_{ij}\ge0$，单位自旋 $S_i$。写 $N=k+l$，其中 $k,l\in\{1,2\}$，第一块活动，第二块被动。记 $s_i$ 为活动块的长度平方，$\mu$ 为整张振幅表的律。给定表，两块的单位方向图相互独立，点积二点分别记为 $G^+_{uv},G^-_{uv}$。全模型点积二点记为 $G_{uv}$。在整张表上定义
$$
 B_i^+=\tfrac12\sum_j J_{ij}\sqrt{s_j/s_i}\,G^+_{ij},
 \qquad B_i^-=\tfrac12\sum_j J_{ij}
               \sqrt{(1-s_j)/(1-s_i)}\,G^-_{ij}.
$$
两式在端点都取连续延拓。因活动配分与被动配分按两套长度各自只含偶数次幂，$B_i^+$、$-B_i^-$ 正是它们对 $s_i$ 的对数导数。单点先验的导数不在其中。

## 一般测试的真实变温

令 $F=F_\beta(s)$ 光滑、逐点不减。写 $\mu_i^s$ 表示给定第 $i$ 处平方长度为 $s$ 后的期望，置
$$
 \begin{aligned}
   p_i(s)&=\mu_i^s F,\\
   P_i(s)&=\mu_i^s\partial_{s_i}F+
                        \operatorname{Cov}_{\mu_i^s}(F,B_i^+),\\
   Q_i(s)&=-\operatorname{Cov}_{\mu_i^s}(F,B_i^-).
 \end{aligned}
$$
则 $P_i,Q_i\ge0$，$p_i'=P_i+Q_i$。两项里的条件协方差取平均后恰是无条件协方差。若 $F$ 只通过 $\beta s$ 依赖 $\beta,s$，还有
$$
       \boxed{\quad
          \beta\frac d{d\beta}\mu F
                 =\sum_i \mu[s_i p_i'(s_i)-Q_i(s_i)] .
                 \quad}                                             \tag{1}
$$
这里包括只用某个子图的活动方向层读数。该式分开了增大一个活动长度与同步缩小一个被动长度的两种作用。

事实上给定 $s_i$ 后，$B_i^+$ 对其余变量不减，$B_i^-$ 不增。用两块内的 Griffiths 或 Ginibre 及[振幅的格条件](../resample/spray.md#半径的最大外界和最小外界)，得到协方差的符号，微分条件密度就是 $p_i'$。关键是
$$
                  \mu_i^s B_i^+=\mu_i^s B_i^-=
                            \tfrac12\sum_j J_{ij}G_{ij},             \tag{2}
$$
因为按整个 $S_i$ 条件化时，$\mathbb E[S_j\mid S_i]=G_{ij}S_i$。故没有两项条件均值间的协方差。$\mu$ 的对数密度的温度导数乘 $\beta$ 是 $\sum_i[s_i B_i^++(1-s_i)B_i^-]$ 的中心化。再用 (2) 及 $\beta\partial_\beta F=\sum_i s_i\partial_{s_i}F$ 即证 (1)。整个证明不用对有奇性的单点先验分部。

## 点积的条件响应是仿射函数

取
$$
                   F=\sqrt{s_u s_v}\,G^+_{uv}.
$$
$F$ 逐点不减且 $\mu F=kG_{uv}/N$。固定位置 $i$，只把接触 $i$ 的边强乘 $\sqrt t$，并固定 $S_i$ 沿第一根轴 $X$。令 $Y$ 是任一垂直轴，$e_i=\mathbf1_{i=u}+\mathbf1_{i=v}$，定义
$$
 b_i(t)=t^{e_i/2}\mathbb E_{i,t}(Y_uY_v),\qquad
 c_i(t)=t^{e_i/2}\mathbb E_{i,t}(X_uX_v-Y_uY_v).
$$
无自变量时在一处取值，撇号为 $t=1$ 的导数。则
$$
       \boxed{\begin{aligned}
            p_i(s)&=k b_i+s c_i,\\
            P_i(s)&=k b_i'+s c_i'+(1-s)c_i,\\
            Q_i(s)&=-k b_i'-s c_i'+s c_i .
       \end{aligned}}                                               \tag{3}
$$
因此 $0\le -k b_i'\le \min(c_i,c_i')$，$0\le k b_i'+c_i'\le c_i$。特别是星形伸缩下 $0\le c_i'\le2c_i$。

为证 (3)，让 $i$ 的活动和被动平方长度分别等于 $x,y$，不要求和为一。改动后计算活动块两点乘积时，端点若在 $i$ 也用改动后的长度。两块配分对这两个数的对数导数恰为 $B_i^+,B_i^-$。用 $t=x+y$，把固定的向量旋转到 $X$ 方向，绕此方向的对称性给活动块点积的期望
$$
                        k b_i(t)+(x/t)c_i(t).
$$
在 $x=s,y=1-s$ 分别对 $x$ 和 $y$ 微分，所得为 $P_i(s)$ 和 $-Q_i(s)$。这一步不要求 $s$ 是均值 $k/N$。非负性直接在 $s=0,1$ 使用即可。

## 以开迹的不同访问点为权

假设 $G_{uv}>0$。由 (1)、(3) 得到
$$
  \boxed{\quad
   1+\beta\partial_\beta\log G_{uv}
       =\sum_{i:c_i>0}\frac{c_i}{G_{uv}}
              \left(1-\frac Nk\,q_i\right),\qquad
           q_i=\frac{\mu Q_i(s_i)}{c_i}\in[0,1] .
            \quad}                                                  \tag{4}
$$
这里要加一，因为 $F$ 的端点显含长度，$\sum s_i\partial_i F=F+\beta\partial_\beta F$，即 (1) 应用于 $\beta F$。按 (3) 只须计算
$$
       c_i q_i=\frac lN Q_i(0)+\frac kN Q_i(1).
$$
用[未擦圈的开迹](../resample/circulation.md#一条迹与余图) $\gamma$，有精确概率
$$
               c_i/G_{uv}=\Pr_\gamma(i\in\gamma),\qquad
    1+\beta\partial_\beta\log G_{uv}
       =\mathbb E_\gamma\sum_{i\in V(\gamma)}
                         \left(1-\frac Nk\,q_i\right).              \tag{5}
$$
第二式只对访问过的不同点求和，反复访问只计一次。

事实上可暂不在 $i$ 作配对，固定 $S_i=e_X$，其它点按球面矩完全配对。没有外腿时，以 $i$ 为两端的每段都给一，与在 $i$ 补全全部配对再相加相同。有 $u,v$ 两根外腿时，若两腿已经接通且未到达 $i$，它们对 $X_u X_v-Y_uY_v$ 的贡献相消。若都到达 $i$，贡献一，与点积插入时相同，且无论在 $i$ 怎样补全配对，开迹都命中 $i$。原先直接放在 $i$ 的腿按零长段处理。两种插入用同一配分归一，故得第一式。对每个 $N$ 这个命中概率公式都适用，$k,l\le2$ 的限制用于 $q_i$ 的两侧符号。

一项不需要估计振幅重权的单侧界是
$$
   1+\beta\partial_\beta\log G_{uv}
       \ge \frac N{kG_{uv}}\sum_i\mu(\partial_{s_i} F)
                      -\frac l{kG_{uv}}\sum_i c_i .
$$
这是由非负的活动块条件协方差直接得到。对 (4) 精确式，只要按 (5) 的命中概率加权后 $q_i$ 的均值不超过 $k/N$，即得 $\beta G_{uv}$ 随 $\beta$ 不减。对所有立方周期盒各点对有此比较，就能让发散集向上封闭，并由[整个周期平均的极限](../../../ising-to-o-n/work/phase-diagram/loop.md)排除重入。这里的两项正性仍允许平均值落在 $k/N$ 两侧，没有得到相消后的方向。

## 真正增加一个点的全部入射边

取 $i\ne u,v$，按 (3) 的方式把接触 $i$ 的每条边乘 $\sqrt t$，在**改动后的真实图**抽开迹。记 $p(t)$ 为命中 $i$ 的概率，此处与条件均值 $p_i(s)$ 区分。若 $0<p(t)<1$，令
$$
      \tau(t)=t\,c_i'(t)/c_i(t),\qquad
      \eta(t)=-t\,b_i'(t)/b_i(t).
$$
则
$$
    \boxed{\quad 0\le\tau\le1,\quad
      0\le\eta\le\frac N{k}\frac{p}{1-p}\tau,\quad
            t\partial_t\log\frac{p}{1-p}=\tau+\eta .\quad}         \tag{6}
$$
特别是星形变强时，开迹命中该星中心的概率不减。又若 $n_i$ 计在 $i$ 处的总配对数，包含开迹与余图，在 $t=1$ 处有
$$
 \begin{aligned}
   \tau&=\mathbb E_\gamma(n_i\mid i\in V(\gamma))-
                               \tfrac12\sum_j J_{ij}G_{ij},\\
   \eta&=\tfrac12\sum_j J_{ij}G_{ij}-
                                \mathbb E_\gamma(n_i\mid i\notin V(\gamma)).
 \end{aligned}                                                     \tag{7}
$$
因而真空的访问期望夹在开迹命中和未命中两种条件的访问期望之间。这里 $n_i$ 不含虚拟串接或删边得到的次数。

确实在任一基点 $t>0$ 重用 (3)，给 $0\le-k t b_i'\le t c_i'$。$G_{uv}(t)=N b_i(t)+c_i(t)$，$p(t)=c_i(t)/G_{uv}(t)$，故只须补 $\tau\le1$。对于此项，删去 $i$，给其余点沿 $X$ 加场 $\sqrt t\,J_{ij}$，$c_i(t)$ 正是 $\zeta_u\zeta_v$ 的均值，其中 $\zeta=X+\mathrm iY$。在[同号源的二阶符号](../anisotropy/harmonic.md#改变场强的两个界)中用两荷平衡，把 $\zeta$ 的源改成 $t J_{ij}/2$，$\bar\zeta$ 的源改成 $J_{ij}/2$，这个均值变成 $c_i(t)/t$。它是依次插入两枚同号标签的两个比的乘积，每个都随第一张源表增加而不增。该证明允许两枚标签位置不同，并可把为零的源改成小正数再取极限。最后 (7) 来自对 (5) 的命中与未命中未归一化权分别求导，所有入射边的次数和恰是 $2n_i$。

例如三维最近邻三分量，在 $m_*(\beta)=0$、$\beta\le0.9$ 的大偶周期上，真空访问期望趋向 $3\beta g$，其中 $g<0.3406$ 由[无质量界](../erosion/spherical.md)得到。因此 $\tau\ge1-3\beta g-o(1)>0.08$，一致于不同位置 $i\ne u,v$。这也可用于任意 $t\le1$，因为同一真空的 $n_i$ 律只乘 $t^{n_i}$ 再归一。若没有命中路或没有绕过 $i$ 的路，则 $p$ 恒为零或一。命中与未命中两类的真实温度成本仍需按 (4) 合起来比较。
