# 按未用边逐步耗尽得到一族零散度转角

**研究推导，待复核。** 任意有限零场球面铁磁图，$N\ge2$，下文两根实轴 $X,Y$ **不带** $\sqrt2$。一组只依赖 $Y$ 的转角可以逐点消去[转角分部的磁源](../elliptic/space.md#恒等式)。在符号 Ising 图上，这组系数还给出正的终点分解。它有[单点更新分解](../cascade/glauber.md#有限时刻的提升)的线性投影性质，同时能逐配置搬运任意奇偶表上的一个标号。

## 从非负整数边表到光滑角

令 $J_{ij}=J_{ji}\ge0$，$J_{ii}=0$，写
$$
             U(y)=\sum_{i<j}J_{ij}y_i y_j .
$$
固定任意格点实表 $a$。对非负整数边重数 $n=(n_e)$，在 $i$ 起步，每次在本点未用的入射边副本中均匀选一个，删去这一个并沿它走到另一端。无可选边时终止。以 $\tau$ 记终点，$b_i(n)=\mathbb E_{i,n} a_\tau$。定义
$$
  P_i^a(y)=\sum_n b_i(n)
           \prod_{e=uv}\frac{(J_{uv}y_u y_v)^{n_e}}{n_e!},\qquad
             c_i^a(y)= e^{-U(y)}P_i^a(y) .
$$
固定图上各级数连同任意阶导数在复紧集上一致绝对收敛。全一表给 $c_i^1=1$。

记 $\partial_i=\partial/\partial y_i$。则
$$
       \boxed{\qquad
          \partial_i P_i^a=\sum_j J_{ij} y_j P_j^a,\qquad
          \partial_i c_i^a+\sum_j J_{ij}(c_i^a-c_j^a)y_j=0 .
                  \qquad}                                           \tag{1}
$$
确实 $d_i=\sum_j n_{ij}$ 非零时的第一步递推为
$d_i b_i(n)=\sum_j n_{ij} b_j(n-e_{ij})$，这里 $e_{ij}$ 是单枚无向边，仅对重数非零的项使用。左侧乘积正好是 $y_i\partial_i$ 所给因子，换指标即得。边界值为 $c_i^a|_{y_i=0}=a_i$。

令 $\mathcal R_i X_i=-Y_i,\ \mathcal R_i Y_i=X_i$，其它位置及色不动。则
$$
           \mathcal V_a=\sum_i c_i^a(Y)\mathcal R_i
$$
保持 Gibbs 概率。因为相对独立球面测度，每一常速旋转散度为零。乘上系数并加入 Gibbs 指数后，散度恰为 (1) 第二式的左侧乘 $X_i$ 再求和。故全体光滑 $F$ 都有 $\mathbb E\mathcal V_a F=0$，有限图的流也全时存在。

## 终点的正性

固定 $Y_i=r_i\sigma_i$ 的绝对值 $r_i>0$，令 $\sigma_i=\pm1$。条件符号律为 $p(\sigma)\propto e^{U(r\sigma)}$，可另给定 $Y$ 以外的所有真实坐标。用 $\mathbb E_\sigma$ 表条件均值，$K_{ij}=\mathbb E_\sigma\sigma_i\sigma_j$。令

$$
            M_{ij}=\sigma_i\sigma_j\,c_i^{\delta_j}(r\sigma) .
$$
则对每份符号表
$$
  \boxed{\begin{gathered}
      M_{ij}\ge0,\qquad
      p(\sigma) M_{ij}\ \text{不依赖}\ \sigma_j,\qquad
      \sum_j M_{ij}\sigma_j=\sigma_i ,\\
            \mathbb E_\sigma M_{ij}=K_{ij} .
   \end{gathered}}                                                   \tag{2}
$$

为证前两项，将 (1) 从 $0$ 积分到 $y_i$，得
$$
       P_i^a(y)=a_i e^{U(y|_{y_i=0})}
          +\sum_l J_{il}y_i y_l
                           \int_0^1 P_l^a(y|_{y_i\mapsto t y_i})\,dt .
$$
反复展开。每一步的符号因子是出发点和到达点的两个符号之积，整条路的乘积为 $\sigma_i\sigma_j$。终止在 $j$ 时 $y_j$ 已置零，终项指数没有 $\sigma_j$。反复展开在每个边幂系数上只需有限步，取绝对值的全和至多 $\|a\|_\infty e^{U(r)}$，可直接换序。第三项来自 $c_i^1=1$。将第三项乘 $\sigma_j$ 再取期望，利用第二项使所有其它终点的项消失，即得最后一式。

对任意 $f,a$，写
$$
        B_f(a)=\sum_i f_i Y_i c_i^a(Y)
                     =\sum_j a_j \sigma_j\sum_i f_i r_i M_{ij}.
$$
则 $\sum_i f_i r_i M_{ij}\ge0$ 当 $f\ge0$，且

$$
       \boxed{\qquad
          \mathbb E_\sigma B_f(a)Y(h)
                       =\mathbb E_\sigma Y(f)Y(ah)
                     \qquad\text{对任意实表 }h .
             \qquad}                                                \tag{3}
$$
这里 $Y(h)=\sum_i h_i Y_i$，系数可依赖已经给出的资料。

## 奇偶表

令 $A$ 为任意点集，$\sigma_A=\prod_{k\in A}\sigma_k$。以 $r$ 取上述非负边权，按边重数展开各幂，限制奇度点恰为 $A$。记未归一边重数的积分为 $\mathcal Z_A$，除以 $\mathcal Z_A$ 后的均值在下式标为 $A$。若 $\mathcal Z_A=0$，对应右侧按零读。则
$$
            \mathbb E_\sigma[c_i^a(Y)\sigma_A]
              =\frac{\mathcal Z_A}{\mathcal Z_\varnothing}
                      \mathbb E_A b_i(n) .                         \tag{4}
$$
直接在 $P_i^a$ 中平均符号即可。一次耗尽以后，从 $i$ 出发的路若终止于 $j\ne i$，它在 $j$ 消去奇数条入射边，而且该处不再有剩余边。因此 $j\in A$。若 $i\in A$，路也不可能在 $i$ 耗尽，因为回到 $i$ 须用掉偶数条该点的边。故右侧 $b_i$ 只使用 $A$ 中除去 $i$ 的点及 $i\notin A$ 时的 $i$ 本身。特别地
$$
 \mathbb E_\sigma c_i^a(Y)=a_i,\qquad
       \mathbb E_\sigma[c_i^a(Y)Y_iY_j]=a_j r_i r_j K_{ij}.
$$

## 两次搬运的余边

为明确平方时的障碍，把 (2) 的展开写成非负测度 $\nu_{ij}$。一条从 $i$ 到 $j$ 的有限步列在每步取 $t\in[0,1]$，初始 $p=\mathbf1$，从 $u$ 到 $v$ 这步用权
$$
             J_{uv} r_u r_v p_u p_v\,dt,\qquad p_u\gets t p_u .
$$
止于 $j$ 后将 $p_j$ 置零。对所有步列相加得 $\nu_{ij}$，包含允许的零步。则
$$
        M_{ij}=\int \exp\{U(pY)-U(Y)\}\,d\nu_{ij}.
$$
两条路分别用 $p,p'$，定义
$$
        J'_{uv}=J_{uv} r_u r_v
                    (p_u p_v+p'_u p'_v-1).
$$
对任意两份搬运有
$$
   \mathbb E_\sigma[\sigma_j M_{ij}\,\sigma_l M_{kl}]
      =\iint
       \frac{\sum_{\sigma}\sigma_j\sigma_l
                        \exp(\sum_{u<v} J'_{uv}\sigma_u\sigma_v)}
            {\sum_{\sigma}\exp(U(r\sigma))}
                  \,d\nu_{ij}\,d\nu_{kl} .                         \tag{5}
$$
这只是把两个指数乘回原密度，$|J'_{uv}|\le J_{uv}r_u r_v$。每条接到 $j$ 或 $l$ 的余边都非正。若 $j,l$ 不同且不相邻，还要求 $j$ 的某邻点在第二条路上，$l$ 的某邻点在第一条路上，否则至少一枚端点没有余边，符号和为零。其它位置的余边可有两种符号。

## 格点后果

取[条件二点核](derivative.md#条件核与系数)的三维模型与假设，给定全部实轴绝对值。磁轴换成这里的 $Y$，$f_i=\sqrt2 f(i/R)/(R^3\sqrt{g_R})$，母窗非负、非零、光滑紧支。取有界光滑空间函数 $a$，使某偏导在母窗支撑上处处非零，格点按 $i/R$ 取值。置
$$
            D_j=\sigma_j\sum_i f_i r_i M_{ij} .
$$
有
$$
     \boxed{\quad
       \mathbb E B_f(a)^2=
          \mathbb E[Y(f)Y(a^2 f)]-
              \frac12\sum_{j,l}(a_j-a_l)^2\mathbb E[D_jD_l]
                         \longrightarrow\infty .
           \quad}                                                   \tag{6}
$$
确实 $\sum D_j=Y(f)$，对 $a^2$ 用 (3) 给出等号。由 (3)，在给定绝对值的符号图上，$B_f(a)$ 投影到指定盒内的所有单点磁腿时，投影的平方范数恰为[逆矩阵能量 (5)](derivative.md#逆矩阵能量)的 $B$。该能量在正概率的事件上发散，得 (6)。此处仍取体积在先的下极限。尚未在 (5) 中对负相关的累积给出足够的上界。
