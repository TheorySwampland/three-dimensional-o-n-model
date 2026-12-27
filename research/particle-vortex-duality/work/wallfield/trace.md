# 用一张真实壁的边缘律检验阵列增压

**研究推导，待复核。** 从[反射阵列的上界问题](../failure/fold.md#先长阵列与先送尺度)分离出欧氏壁的相对熵。此处只用真实未开壁的真空和一份单胞源按反射铺满后的正律。费用中不含两份相同的真空面积项。在一整段无源带上移动测量壁时，所得判据不付壁数。尚缺的是下文壁亲和系数自身的下界。

## 撤掉一组胞

先用[有限环面的记号](bias.md#有限环面的二次上支撑)，将单胞字母写成实函数 $V_B$，按同一方向反射，用 $\mu$ 表无偏律，
$$
          V=\sum_B V_B,\qquad p=m^{-1}\log E_\mu e^V,\qquad
          p_2=m^{-1}\log E_\mu e^{2V},\qquad
          d\nu=e^{V-mp}d\mu .
$$
可取 $V_B=(v_N,X_B)$，也可取实的有界连续局部读数，均支在各自开胞内。$m$ 为胞数。给定内胞集 $I$，写 $n=|I|,\ V_I=\sum_{i\in I}V_i$。取
$$
            p_I=n^{-1}\log E_\mu e^{V_I},\qquad
                          \Delta=n(p-p_I)\ge0.
$$
非负性由[逐胞棋盘 (3)](../bound/chess.md#带实面源的棋盘)，对有界字母同一反射证明适用。另选 $g$ 个余带胞 $G$，与 $I$ 不交，令 $V_G$ 为其源和，$O$ 为其余胞。取任一把 $V_I$ 和 $V_O$ 严格分开的原格闭壁，支在 $G$ 内的源可在壁的任一侧或者穿壁。$G$ 可空。以 $W$ 表壁数据，格立方壁可取壁站模长、切向键角和壁面整数。也可用足够分离的几格厚壁数据。

记 $\mu_W,\nu_W$ 为两份边缘律，$\rho_W=\int\sqrt{d\mu_W\,d\nu_W}$ 为 Hellinger 亲和系数。定义一份只在真空下计算的函数
$$
                 r(W)=E_\mu[e^{V_I}\mid W]/E_\mu e^{V_I} .
$$
有
$$
 \boxed{\begin{aligned}
  E_\mu r&=1,\qquad
       E_\nu[e^{-V_G}r^{-1}]\le e^{-\Delta-gp},\\
  E_\nu r^{-1/2}&\le
           \exp\{[-\Delta+g(p_2-2p)]/2\},\\
    -4\log\rho_W&\ge \Delta-g(p_2-2p),\\
  \operatorname{Ent}(\nu_W\mid\mu_W)
              &\ge\Delta-g(p_2-2p).
 \end{aligned}}                                                     \tag{1}
$$
$G$ 空时亲和式改为 $-2\log\rho_W\ge\Delta$。这些常数没有格距、物理长度或面积因子。更强地，若 $G$ 空，则以 $\mu^I$ 记只加 $V_I$ 的律，有
$$
    \Delta\le E_\nu\log r
      =\operatorname{Ent}(\nu_W\mid\mu_W)
                 -\operatorname{Ent}(\nu_W\mid\mu^I_W).             \tag{2}
$$
因此可只读两份壁相对熵之差。

**证明。** 给定 $W$ 后，内外原格配置在 $\mu$ 下独立。每枚三胞的整数约束只跨壁的一侧，与[壁上反射分解](../bound/chess.md#带实面源的棋盘)相同。于是
$$
  E_\nu[e^{-V_G}r^{-1}]
                =e^{-mp}(E_\mu e^{V_I})(E_\mu e^{V_O})
                \le e^{-mp+np_I+(m-n-g)p}.
$$
此处使用的最后一个上界**只撤掉了** $I\cup G$ 的字母。另一方面，棋盘在 $G$ 中用双剂量给 $E_\nu e^{V_G}\le e^{g(p_2-p)}$。Cauchy 给 (1) 第二行。令 $a=1/2$，若 $G$ 空可用 $a=1$。有
$$
         \rho_W^2\le (E_\mu r^a)(E_\nu r^{-a})
                                \le E_\nu r^{-a}.
$$
又 $r=d\mu_W^I/d\mu_W$。用 Jensen 从负矩得到 $E_\nu\log r$ 下界，再用相对熵的链式恒等式和非负性，得余下各式。实际上一般 $G$ 时 (2) 左边同样可以换成 $\Delta-g(p_2-2p)$。

也有整张铺分的恒等式。将全部胞分为若干不交格盒 $I_j$，$W_j$ 是各自的完整外壁，$W_*=\bigcup_j W_j$。记 $\Delta_j=|I_j|(p-p_{I_j})$，则
$$
 \sum_j\Delta_j
       =\sum_j\left[\operatorname{Ent}(\nu_{W_j}\mid\mu_{W_j})
             -\operatorname{Ent}(\nu_{W_j}\mid\mu_{W_j}^{I_j})\right]
                -\operatorname{Ent}(\nu_{W_*}\mid\mu_{W_*}).        \tag{3}
$$
确实给定 $W_*$ 后各内部独立，且各条件积分只看本盒壁，故联合壁似然比为 $e^{-\sum_j\Delta_j}\prod_j r_j$。这也说明，直接把各壁的熵加起来会多算一份联合壁的信息。

## 同时要求多道壁

取同一组 $I,G,O$，在余带内用任意有限串由内到外嵌套的分隔壁 $W_1,\ldots,W_l$，每次离开所有内胞支撑，且所有外胞支撑仍在最外壁以外。写 $r_k=r(W_k)$。任意 $a>0$ 有
$$
 \boxed{\begin{aligned}
         \mu\{\max_k\log r_k\ge a\}&\le e^{-a},\\
         \nu\{\min_k\log r_k\le a\}
              &\le \exp\{[a-\Delta+g(p_2-2p)]/2\}.
 \end{aligned}}                                                     \tag{4}
$$
$G$ 空时第二行可取 $e^{a-\Delta}$。特别若 $\Delta\ge\kappa n$，$p_2-2p\le K$，$Kg\le\kappa n/4$，取 $a=\kappa n/4$，两行均至多 $e^{-\kappa n/4}$。在 $D^3$ 个胞的立方外围可留厚度 $c_{\kappa,K}D$ 个胞，故允许的壁数在去格距时无上界。

确实取各壁连同外部的递减信息 $\mathcal F_k$。由局部条件律，$r_k$ 正是 $\mu^I$ 相对 $\mu$ 限制在 $\mathcal F_k$ 的密度。反向排列是非负鞅。第一行即最大不等式。再记 $d\widetilde\nu=e^{-V_G}d\nu$，此处不归一。因 $V_O$ 在每份外部都可读，有
$$
              r_k^{-1}=\frac{d\gamma|_{\mathcal F_k}}
                                   {d\widetilde\nu|_{\mathcal F_k}},
   \qquad d\gamma=e^{np_I+V_O-mp}d\mu,\qquad
                      \gamma(1)\le e^{-\Delta-gp}.
$$
故第二行的事件在 $\widetilde\nu$ 下质量至多 $e^{a-\Delta-gp}$。再用
$\nu(E)^2\le\widetilde\nu(E)E_\nu e^{V_G}$
即得。对若干余带互不相交的内盒，可同时给每一盒任选一面壁，(1) 首行对 $\prod_i r_i^{-1}$ 成立，右端用 $\sum_i\Delta_i$ 和总余带数，因为撤去内盒后各自的条件积分都已精确消去。

## 物理面积和观察面积

取真实光滑单胞实源 $v$ 如[有限阵列式 (1)](cut.md#结论)，$R$ 为 $d$ 整倍，$I$ 为 $D^3$ 个胞，$D$ 为二幂。取实现同一单侧极限的共同周期列。按[两种阵列的等式 (6)](cut.md#从周期上界回到一份真空)，
$$
           p\to C_R(v),\quad p_2\to C_R(2v),\quad
                                  p_I\to P_{R,D}(v).
$$
这些极限分别对每个 $R,D,v$ 成立。因而对任意这样的实现列，取 $G$ 空且 $W$ 是完整内盒壁，有
$$
 \boxed{\quad
   0\le C_R(v)-P_{R,D}(v)
       \le \frac2{D^3}\liminf_{\rm 实现列}(-\log\rho_W)
       \le \frac1{D^3}\liminf_{\rm 实现列}
                              \operatorname{Ent}(\nu_W\mid\mu_W).
        \quad}                                                     \tag{5}
$$
最后一步由 $2\log\rho_W\ge-\operatorname{Ent}(\nu_W\mid\mu_W)$。这里先在原格壁上计算，未将未经构造的连续零厚度壁条件律代入。允许在每个 $R,D$ 另选最有利的实现列。对于 $K,\eta$ 固定的[物理面积估计](cut.md#结论)，左端还能直接以 $C_K\eta+C_{K,\eta}R^2D^{-1}\exp[C_{K,\eta}(1+\log(RD))^{1/3}]$ 控制。那条估计没有给右端的壁熵上界。

## 保留统一的真实面涨落界

(4) 中的必要壁分离甚至可在[邻近实源 (2)](bias.md#有限环面的二次上支撑)下读。假设 $p(2v_N)\le K$ 且单胞差 $p(v_N)-p_I\ge\kappa>0$。以 $A\ge4$ 取该页 $v_N'=v_N+u$，整表真实倾斜记为 $\nu'$。每胞实际均值的二阶范数至多 $C\sqrt K$，整表中心化的任意实面线性读数都有参数 $\sqrt{2A}$ 的次高斯界。仍用原来的 $V_I$ 定义 $r_k$，不改变真空。则可取 $A=A(K,\kappa)$、$c=c(K,\kappa)>0$，使 $g\le c n$ 时
$$
          \nu'\{\min_k\log r_k\le\kappa n/4\}
                                  \le e^{-\kappa n/8}.             \tag{6}
$$

确实记 $p'=p(v_N')$，令 $W'$ 为 $G$ 中的新源，加上 $I$ 中仅由 $u$ 产生的源。$e^{-W'}d\nu'$ 在所用余带无源，在内部仍用原来的 $V_I$，故上节的鞅证明给 (6) 的事件在这份有限测度下质量至多
$$
                  \exp\{\kappa n/4-n(p'-p_I)-g p'\}
                                  \le e^{-3\kappa n/4}.
$$
若 $G$ 空，原源和外部新源只用内部、外部和分界壁，也适用。按棋盘，
$$
 \log E_{\nu'} e^{W'/2}
        \le n[p(v_N+3u/2)-p']+g[p(3v_N'/2)-p'] .
$$
第一项用极大性及 $\|u\|^2\le 2K/A^2$ 至多 $C nK/A$。后一项用 $3v_N'/2=(3/4)2v_N+(1/4)6u$、凸性和 Maxwell 至多 $C gK$。取 $A$ 足够大、$c$ 足够小使总量不超过 $3\kappa n/16$。对事件指示用 Hölder，前一份质量取 $1/3$ 次幂，后一份矩取 $2/3$ 次幂，即得 (6)。表的修改允许触及壁，撤去它的费用只在 $I\cup G$ 计算，不含环面总体积。

## 对红外假设的检验

假设真空的所有固定实光滑窗在观察尺度的对数矩一致有界。若 $g(h)/h^3$ 无界，这里 $g(h)$ 取[恒源压强的记法](../failure/fold.md#任意长方体胞)，按[首次增压 (7)](cut.md#剩下的尺度)取 $R\to\infty,\ s\downarrow0,\ v=s\chi e_1$。有 $C_R(v)\ge 3/4$，$C_R(2v)\le q^3$。对每个固定的 $D$，$P_{R,D}(v)\to0$。故沿该列在**每个固定的充分大二幂** $D$、再在各自充分靠后的原格实现上都可取 $\kappa=1/2$，$n=D^3$。任意一串围绕 $D$ 盒、在其外厚度 $cD$ 个胞内的嵌套壁，须同时满足 (4) 的真空小概率和 (6) 的有源大概率。由对两种错误率各取平方根相加，负对数亲和系数至少为 $c' D^3$。此处 $c,c'>0$ 与 $R,D$ 无关。$D$ 也可沿最初的 $R$ 列充分慢地趋无穷。

实际上**一枚胞**已经足够给出一条必要失效。取 $n=1,\ G=\varnothing$，在一个胞内选任意分开其源与其它胞的壁。由于 $E_\mu e^{2V_I}\to1$ 以及条件期望的收缩，$r\to1$ 于真空 $L^2$，但
$$
       \nu'\{\log r>1/8\}\ge1-e^{-1/16}.
$$
这只要求 $s\downarrow0$，有统一的 (2) 型真实面上界。若在这些实倾斜下，单壁分布关于无偏分布一致绝对连续，就排除了这种失效。可把“单壁分布”进一步换成**单一预测量 $r$ 的分布**。这里 $r$ 的原格定义始终只用未倾斜的局部条件核。

若已知[全剂量的单胞界 (5)](../failure/record.md#接到精确系数)，并有[真空红外匹配及 XY 的大剂量上界](../failure/fold.md#先长阵列与先送尺度)，而 $c^*>c_*$，取小的固定 $\delta$ 和大的固定 $s$，$v=sF_\delta$。按[方涡式 (3)](../failure/fold.md#一枚光滑无散方涡)，可将 $a_\delta s/h$ 向下取整到 $d$ 的整数倍。于是沿一列 $R\to\infty$ 有 $C_R(v)\ge(c_*+2\kappa_0)s^3$，但对每个固定 $D$ 的 $\limsup P_{R,D}(v)\le(c_*+\kappa_0)s^3$，$\kappa_0>0$。同样可用 $\kappa=\kappa_0s^3/2$ 及固定的 $K$。故精确系数也只需排除这种体积阶的单壁分离。

(1)–(6) 均以没有切断的真实分布为准。由固定窗匹配尚不能直接推出壁上一致绝对连续，也没有证明这些倾斜态下负对数亲和系数为 $o(D^3)$。这里的额外检验不要求反射空间核或谱投影存在一致范数界。
