# 计入点质量的电阻和任意固定阶矩

沿用[两条场路](resistance.md)和[纵向平方根上界](goldstone.md)的小正场环面，$hV\ge L^\delta$，$0<\delta\le1/2$。本页考虑任意读 $z$ 的光滑实函数 $U$，记
$$
         b_i=m_i\partial_{z_i}U,\qquad b(B)=\sum_{i\in B}b_i .
$$
这一页的 $b$ 可随 $U$ 改变。下文为研究证明，待复核。

## 结论

为便于写层级，取边长 $L$ 为二次幂的立方体，$\mathcal B_n$ 为边长 $n$ 的各级嵌套铺砌，$1\le n\le L$ 取二次幂。对固定 $2\le p<\infty$，取 $q=2p$，有
$$
 \boxed{\begin{aligned}
 \|U-\mu U\|_p\le C_p\Bigg[&
       \bigg(\sum_i\|b_i/m_i\|_q^2\bigg)^{1/2}
      +\sum_{n<L}n^{-1/2}
             \bigg(\sum_{B\in\mathcal B_n}\|b(B)\|_q^2\bigg)^{1/2}\\
      &+(hV)^{-1/2}\|b(\Lambda)\|_q\Bigg] .
 \end{aligned}}                                                      \tag{1}
$$
常数允许依赖 $N,\beta,\delta$，尺寸充分大。中间的和对边长按二次幂求和。紧支源在向外扩散时只在最后一项使用全图常数，因而可以先取体极限，再在固定支撑上撤场。

## 一　到达壳或付出点质量

沿用[壳上的代表](resistance.md#三壳上的代表和六条路)，令
$$
  \mathcal D_i(w)=h\sum_{x\in Q_K(i)} m_x |w_x|^2
    +\beta\sum_{\langle x,y\rangle\subset Q_K(i)}M_{xy}|w_x-w_y|^2 .
$$
这比该文多了第一项。对任意预给定的有限 $p_*>0$，可选固定的 $H,K=5H$ 和相应代表 $p_i$，对 $D_i\ge1$ 有
$$
 \boxed{\begin{aligned}
        m_i^2|w_i-w_{p_i}|^2+\sum_{j\sim i}|w_{p_i}-w_{p_j}|^2
                         &\le D_i\mathcal D_i(w),\\
              \mu(D_i^{p_*}+m_{p_i}^{-p_*})&\le C_{p_*}.
 \end{aligned}}                                                      \tag{2}
$$
$D_i$ 可取使第一式成立的最小常数与一的最大值。下面把小值尾提高到所需的次数。

取 $P>p_*+1$，考察 $s\to\infty$ 时概率至少 $e^{-Ps}$ 的任一事件 $E$，由半径表决定。按[局部电阻第二、三节](resistance.md#二把指数代价限制到固定邻域)，先取 $s\le 10\log(1/h)$。在 (5) 中的 $P$ 可为任何固定正数，算至 (7) 时只取 $S>2P$，不再要求 $S<3$。故给定充分小的 $\zeta>0$，取足够大的固定 $J,H$，在条件于 $E$ 后以趋一概率，各代表壳的边都有 $M_{uv}\ge e^{-4\zeta s}$，而且各相邻代表间有同样下界的有界长度路径。由 $M_{uv}\le m_um_v$，有 $m_{p_i}\ge e^{-4\zeta s}$。只剩下 $i$ 到代表的那一段。

记 $\Sigma$ 为 $i$ 的已选壳。用从 $i$ 出发首次到 $\Sigma$ 的所有简单路径 $\gamma=(x_0=i,\ldots,x_l=y)$，置
$$
                  B_i=\max_\gamma\prod_{k=0}^{l-1}r_{x_k}^2 .
$$
有确定上界
$$
                         m_i\le C_H(h+B_i).                           \tag{3}
$$
事实上给定壳外投影振幅，仍把符号按全图给定振幅的模型计算。固定壳符号为正给上界。将它们并到鬼点，壳内所有场也接至鬼点。用 $\tanh$ 的奇边展开，含源 $i$ 和鬼点的边集必含一条简单连接路，删去后余图的总权至多为偶边配分。路只用壳内点。走到内部场时最后因子至多 $h$，走到正壳时最后只用一条原来的壳边，平行边可保留。每个中间点给一对半径，起点再乘磁化定义中的一个 $r_i$，终点半径上界取一。路径总数及各路径长均由 $H$ 控制，得 (3)。

* 若 $B_i<h$，则 $m_i^2\le 2C_H h m_i$，而 $m_i^2\le 4C_H^2 h^2\le4C_H^2 e^{4\zeta s} h m_{p_i}$。直接用两端点质量控制 $m_i^2|w_i-w_{p_i}|^2$。
* 若 $B_i\ge h$，用达到最大值的路径。在终点 $y$ 取壳上的相邻点 $y'$。由 $M_{yy'}\ge e^{-4\zeta s}$，沿壳边将第二枚腿移至 $y$，再将两枚腿沿 $\gamma$ 逆向移到任一条路边的两个端点。[移动两枚腿](anchor.md#二把两个端头移回所求的边)可一次完成，新增副本数只依赖 $H$。在起始带腿图中截去接触所用路径的副本及场腿总数超过 $C s$ 的项，保留至少一半权重，全部阶乘及配对对数代价为 $O_H(\log(2+s))$。$y$ 处净增加至多四枚半边，$r_y\ge m_y\ge e^{-4\zeta s}$。壳内每点至多净增四枚半边，因子乘积至少 $B_i^2$。因此每条路边有
$$
               M_{uv}\ge B_i^2 \exp[-20\zeta s-O_H(\log(2+s))]
                         \ge c_H m_i^2 e^{-20\zeta s-o(s)} .
$$
  从壳交点再沿壳到代表即可。这里用同一路的代价给 (3) 的上界及电导的下界，消去了原来六条路取小所留的指数。

对 $s>10\log(1/h)$，不必使用 (5)。由固定盒内 $\sum A_u\le S$ 的[单点估计 (7)](resistance.md#三壳上的代表和六条路)，可取壳及连接线上的 $r_u^2\ge e^{-\zeta s}$，只须在选择 $H$ 时也包括此次需要的线数。由[同点两场腿的下界](anchor.md) $M_{uv}\ge c h^2 r_u^2 r_v^2$，故所选壳和代表之间路径均有下界 $c e^{-(1/5+2\zeta)s}$。此时从 $i$ 到代表直接用 $m_i^2/(h m_i)\le h^{-1}$ 和 $m_i^2/(h m_{p_i})\le h^{-1}/m_{p_i}$ 即可。

取 $20\zeta<1/2$。两个范围中，若取 $E=\{D_i>e^s\text{ 或 }m_{p_i}<e^{-s}\}$，以上均与条件概率趋一矛盾。故尾概率至多 $Ce^{-Ps}$，积分得 (2)。

## 二　分部测试的乘子

以 $\mathcal N_q(b)$ 记 (1) 右侧方括号。对任一光滑实乘子 $A(z)$，有
$$
          \left|\mu\sum_i A\, b_i\cdot w_i\right|
          \le C_p \|A\|_{2p/(p-2)}\,\mathcal N_{2p}(b)
                         \left(\mu\mathcal D(w)\right)^{1/2},        \tag{4}
$$
其中 $\mathcal D$ 是[全图能量](goldstone.md#一分离块常数)，$p=2$ 时取无穷范数。确实在 (2) 取 $p_*=p$，就有
$$
             \|A\,Z\,\sqrt{D_i}\|_2
                  \le C_p\|A\|_{2p/(p-2)}\|Z\|_{2p}
$$
对任意随机 $Z$ 成立。用 (2) 将 $w_i$ 换成 $u_i=w_{p_i}$ 时，$Z=|b_i|/m_i$。再用[逐级分散](goldstone.md#二沿各尺度分散零和源)处理 $u$。在每个父块内，子块 $B$ 的均值差所用边流的每边模至多 $C n^{-2}|b(B)|$，共 $O(n^3)$ 条边。同一级重叠有界，$\sum_i\mathcal D_i\le C_K\mathcal D$，所以合用 (2) 与 Cauchy 后在该级得到的代价正是 (1) 中的 $n^{-1/2}$ 项。最后留下 $A b(\Lambda)\cdot\overline u_\Lambda$，用
$$
        |\overline u_\Lambda|^2
       \le \frac{C_K}{hV}\left(V^{-1}\sum_i m_{p_i}^{-1}\right)
                                                       \mathcal D(w).
$$
这是因为每点至多被 $C_K$ 个位置选为代表。以上证明 (4)，没有对乘子求导。

取 $w=\nabla\psi$。由[真实场下的分部及稠密性](../center/ghost.md#有实际场的单符号投影)，$\mu\mathcal D(w)\le\|\mathcal L\psi\|_2^2$。令 $U_0=U-\mu U$，对 $|U_0|^{p/2}$ 的导数取乘子 $A=(p/2)|U_0|^{p/2-1}\operatorname{sgn} U_0$，$p>2$，用一阶光滑逼近即可。于是
$$
         \|U_0\|_p^p\le \|U_0\|_{p/2}^p+
             C_p\mathcal N_{2p}(b)^2 \|U_0\|_p^{p-2}.
$$
$p=2$ 直接对 $U$ 取 $A=1$ 得 (1)。将指数反复减半，低于二时用二阶界，$\mathcal N_q$ 随 $q$ 不减，得一般情形。
