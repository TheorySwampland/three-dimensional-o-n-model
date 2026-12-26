# 同时改变整面时每一片的能量差积分

**条件推导，待复核。** 取[含弱面的正场检验](plane.md)的 W、H、U。这里在同一路径上证明[单轴能量差](clean.md)的每一片积分一致有界。片外可以同时改动任意多条弱面内的边，允许这些键穿过用于比较的正边界。

## 局部量

固定至多 $m$ 张仿射平面 $\Sigma$。各边强度 $J_e(t)$，$0\le t\le1$，分段连续可微、非降、取值于 $[0,\beta_\chi]$，在离 $\Sigma$ 超过两格时恒为 $\beta_\chi$。写 $v_e=J'_e$，边取一端为 $x_e$。用一个半开二进格 $P$，边长 $s\ge1$，中心 $x_P$ 可取整，$P\subset x_P+Q_s$。以它为心取
$$
    D_P=Q_{64s},\qquad V_P=\partial Q_{32s},\qquad Y_P=\partial Q_{4s}.
$$
只要求 $D_P$ 在原图内满足所述强度条件。记 $g_e$ 为 $D_P$ 自由图的能量 $E_e=\cos(\theta_i-\theta_j)$ 的均值，$g_e^h$ 表另加非负纵场 $h$ 后的均值，集合当作场指硬钉正。置
$$
     d_{P,e}(t)=g_e^{V_P}-g_e,\qquad
     A_P(t)=\sum_{x_e\in P} v_e(t)d_{P,e}(t).
$$
这里比较两图时都使用当前时刻各自区域内的**全部实际强度**。则
$$
                  \boxed{\qquad
                \sup_P\int_0^1 A_P(t)\,dt\le C .
                  \qquad}                                        \tag{1}
$$
常数只依赖 $m$ 和模型界。$P$ 平移及网格选择任意，$D_P,V_P$ 的固定比例也可放大。下文会先证一个不涉及积分的递推。

## 外场误差的加权分解

固定 $P,t$，略去下标 $P$。取 $\varepsilon>0$，在 $R=4s$ 用[弱面正场 (1)](plane.md#结论)，得到 $w$ 的分布 $\nu$。只在 $s$ 充分大时使用此步。令
$$
    L_w(y)=\frac{dP_{w+V,Y}}{dP_{w,Y}}(y),
    \qquad \lambda_w(y)=(1-L_w(y))_+ .
$$
由[对齐最大性](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，
$$
     L_w(y)\le\exp F(Y,V\mid w).
$$
确实先用有限纵场 $v$ 代 $V$，给定 $Y$ 后对 $v$ 的强度微分，$Y$ 对齐时所见纵磁化逐点最大，再取硬钉极限。故
$$
      E_w\lambda_w=1-E_w\min(1,L_w)
               \le 1-e^{-F(Y,V\mid w)}
               \le F(Y,V\mid w).
$$
由 (1) 所用的正场检验，对 $\nu$ 平均至多 $\varepsilon$。另由同样的最大性及 H，
$$
                    dP_{w,Y}\le C\,dP_{0,Y},                       \tag{2}
$$
此处 $C$ 与 $\varepsilon$ 和 $w$ 的大小均无关。上界只用 $F(Y,w\mid0)\le 2\log(2) T(Y,\operatorname{supp} w)$，两者有正比例间距。

给定 $Y=y$ 后，$E_e$ 的条件均值 $g_e(y)$ 不受 $w,V$ 影响。又 $g_e^Y-g_e(y)\ge0$。由 Ginibre 和 $E_w L_w=1$，
$$
 \begin{aligned}
    d_{P,e}
       &\le g_e^w-g_e + (g_e^{w+V}-g_e^w)\\
       &\le g_e^w-g_e
          +E_w\big[\lambda_w(Y)(g_e^Y-g_e(Y))\big].
 \end{aligned}                                                      \tag{3}
$$
令
$$
         b(y)=\int \lambda_w(y)\,
                      \frac{dP_{w,Y}}{dP_{0,Y}}(y)\,d\nu(w).
$$
则 $0\le b\le C$，$E_0 b\le\varepsilon$。特别是 (3) 余项平均后恰化为**无场图**中 $E_0[b(Y)(g_e^Y-E_e)]$ 的上界。这里只替换了 $Y$ 边缘，未把给定外场时的开闭图逐处改为零场。

## 逐边缩小

令 $p=4\gamma>2$ 如[两色截断穿越](../risk/bands.md)。选 $0<\theta<1$ 使 $q=p(1-\theta)>2$。对 $s$ 足够大及 $x_e\in P$，取包含 $x_e$ 的各级子格 $P_j$，边长 $s_j=2^{-j}s$，$j_0\le j\le k=\log_2 s$，$j_0$ 为充分大固定整数。则有
$$
 E_0[b(Y)(g_e^Y-E_e)]\le C\varepsilon^\theta\!
       \left(\sum_{j=j_0}^k 2^{-qj}d_{P_j,e}
                           + 2^{-qk}\right).                       \tag{4}
$$
为此在自由图 $D_P$ 中生成一份两色开闭。以 $P_j$ 为心，在半径 $128s_j$ 到 $s$ 的带上作[首次成功检查](score.md#同一图上的逐边得分)。选 $j_0$ 使每道带内外比至少 $32$，且 $D_{P_j}\subset D_P$。失败即两色各有至少两枚不同的带内穿越簇，记为 $D_j'$。由两色截断穿越，
$$
         E_0[b(Y)\mathbf1_{D_j'}]
            \le \min(\varepsilon,C2^{-pj})
            \le C\varepsilon^\theta 2^{-qj}.
$$
先前各次检查都可从当前内盒外的开闭恢复。首次成功时只须给整幅一色，另一色的至多一枚可接入并触及 $Y$ 的簇加真号，及不接入的簇的号，即可恢复 $Y$。故[单轴能量差 (2)](clean.md#两重余量)对当前成功事件和非负权 $b(Y)$ 成立，右侧用 $C d_{P_j,e}$ 乘该事件的加权质量。它首次至多 $\varepsilon$，以后至多为前一档失败的加权质量。全失败时用能量差至多二。这证明 (4)。

## 软场项的同时积分

对固定 $w$，全部 $v_e(g_e^w-g_e)$ 非负。用 $Z_{D,t}$ 表 $D$ 中当前强度的配分函数，故
$$
 \begin{aligned}
    \int_0^1\sum_{x_e\in P}v_e(g_e^w-g_e)\,dt
       &\le \left[\log\frac{Z_{D,t}(w)}{Z_{D,t}(0)}\right]_{0}^{1}
        \le \log E_{D,1}\exp\Big(\sum_i w_i\cos\theta_i\Big)
        \le C_\varepsilon .
 \end{aligned}                                                      \tag{5}
$$
最后用[零场同色高斯上界](../../os/vector/twist.md#两源四阶界)、Ginibre 补边和 W 下 $Q_{32s}$ 中二点和至多 $Cs^6 a_s^2$。即使正在改变的键紧贴场的支撑，(5) 仍成立。$\nu$ 在整段上相同，故平均也满足 (5)。

对 (3) 先平均，再乘各速度求和。记 $B_P=\int_0^1 A_P$，由 (4)、(5)，
$$
       B_P\le C_\varepsilon+
             C\varepsilon^\theta
             \sum_{j=j_0}^k 2^{-qj}
                   \sum_{P'\subset P:\,s(P')=2^{-j}s}B_{P'}
             +C\varepsilon^\theta s^{2-q}.
$$
这里只需取含活动边的子格。第 $j$ 档这类格至多 $C_m 2^{2j}$，末项用了 $\sum_{x_e\in P}\int v_e\le C_m s^2$。先取 $\varepsilon$ 足够小，使
$$
                 C C_m\varepsilon^\theta
                      \sum_{j\ge j_0} 2^{-(q-2)j}\le 1/2 .
$$
再对未应用正场检验的有界尺度以 $B_P\le C_m s^2$ 起步，按 $s$ 归纳得 (1)。

(1) 可用于一次改动完整面上所有键的连续路径。它仍将局部积分放在上确界之内。[反向密度的充分条件 (4)](clean.md#对整面所需的估计)需要对瞬时上确界积分，或直接控制相应有权失败数的条件期望积分，这里还未得到。
