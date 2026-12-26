# 带有实场时的整份秩一增边

**研究推导，待复核。** 在[一份秩一增边](../fock/arm.md#结论)的连续删步中，原来的场必须垂直于增边所在的颜色空间。这里把增边扩展到已有实场的方向，特别允许所有颜色一起增边。已有的场可以随点变化且彼此不共线，只需在两根轴上共用同一空间窗。主要做法是把实场参数和两根空轴给出的平方长度放在同一抛物面上。下面的证明也适用于[高斯槽](direction.md)。

## 图和结论

有限图 $\Lambda$ 上取 $N\ge3$，单位球面自旋，无向边 $J_{ij}\ge0$ 各计一次。正交分解
$\mathbb R^N=E\oplus L$，$d=\dim L\ge2$，$\alpha=d/2$。固定 $h_i\in E$、$a\in L$、非负列 $v$，$s_v=\sum_i v_i s_i$。除原图的铁磁边外，加
$$
   \sqrt2\sum_i h_i\cdot s_i+\sqrt2\,a\cdot s_v
             +x|\operatorname{proj}_L s_v|^2
             +B[\operatorname{proj}_E s_v,\operatorname{proj}_E s_v],
       \qquad x>0,\quad 0\preceq B\preceq xI_E .                      \tag{1}
$$
$B=xI_E$ 就是全分量增边。配分 $Z_x$ 用完整的 (1)，$Z_x(q)$ 则先将所有自旋乘指定半径 $\sqrt{q_i}$，包括场项在内。

按[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)读任意条指定配对的桥。每次停留用 Lebesgue 时间，含末次停留，总时间表为 $T$。对 $0\le y\le x$，每步 $i\to j$ 用
$$
             J_{ij}/2+y v_i v_j
$$
含新增自步。全表只乘一次
$$
    \mathbf1_{\{T<\mathbf1\}}
       \frac{Z_x(\mathbf1-T)}{Z_x(\mathbf1)}
                           \prod_i(1-T_i)^{N/2-1}.
$$
尤其当 $a\ne0$ 时所计的是**直接相接**的桥。将 $L$ 中一根轴取成垂直于 $a$，其 $\sqrt2$ 倍自旋坐标的协方差正是 $y=x$ 时的单桥核，固定这根色的两端不能接到场腿。可按实分量的幂展开接线，沿此色传播的每步正是上述权重，整份未标记场和边在剩余半径上求和。

记单桥核为 $K_y$，$k$ 条桥各从 $w_j$ 至 $v$ 的总质量为 $C_k^y(\mathbf w)$，按端权作多线性延拓，$C_0^y=1$。则任意 $k\ge0$、$w_j\ge0$ 和实列 $f$ 满足
$$
   \boxed{\quad
    C_k^y(\mathbf w) C_{k+2}^y(\mathbf w,f,f)
                        \le C_{k+1}^y(\mathbf w,f)^2 .
             \quad}                                                 \tag{2}
$$
相应地
$$
 \boxed{\qquad
   \frac{dK_y}{dy}\preceq K_y v v^\top K_y,\qquad
   K_{y_1}\succeq (K_{y_2}^{-1}+(y_2-y_1)vv^\top)^{-1}
                      \quad(0\le y_1\le y_2\le x).
              \qquad}                                               \tag{3}
$$
与所引秩一增边的证明相同，沿单桥标记一份新增步并在该处切开得 $K_y'(f,f)=C_2^y(f,f)$，包括自步。用 (2) 再积分逆阵即得 (3)。$K_x$ 正定由协方差的满支撑得到，故向下延拓时最小特征值有正底。步和逐项微分可用时间总量不超过点数、固定步数的单纯形阶乘分母。零窗和奇异 $B$ 由连续性处理，以下先取各窗 $v,w_j$ 严格正且 $B$ 正定。

## 使实场的位移成为仿射变量

取 $L$ 中两根正交轴记 $z_i=s_i^1+\mathrm i s_i^2$。考虑未归一配分
$$
    F(p)=\int\exp\left(
        \sum_{i<j}J_{ij}s_i\cdot s_j+
            \sqrt2\sum_i h_i\cdot s_i+z_p+\bar z_v\right)\,d\sigma,
           \qquad F_k=\partial_{w_1}\cdots\partial_{w_k} F .
$$
$\sigma$ 为球面概率的乘积。令
$$
    u\in E,\qquad s>|u|^2/2,\qquad r=s-|u|^2/2,\qquad
               p_i(s,u)=s v_i+h_i\cdot u .                           \tag{4}
$$
此处的 $s$ 是一个标量变量。尽管 $p_i$ 可以为负，$F_k$ 在整个 $p(s,u)+\mathbb R_+^{\Lambda}$ 上严格正，且在 $p(s,u)$ 处
$$
                          -\nabla_p^2\log F_k\succeq0.               \tag{5}
$$

先说明正性。在所有项中换成给定平方半径 $q$ 的自旋，以 $\prod_i q_i^{N/2-1}\,dq_i$ 作径向测度，对 $q_i$ 同时作 Laplace 变换。参数 $\xi_i$ 充分大时，令
$$
               R=(\operatorname{diag}\xi-J/2)^{-1}.
$$
直角坐标的实高斯积分给 $F(p)$ 的变换为
$$
    C\det(R)^{N/2}
          \exp\left\{\tfrac12\operatorname{tr}(h^\top R h)
                                          +p^\top R v\right\},
$$
$C$ 与场无关，$h$ 以各场为行。在 (4)，指数恰好是
$$
 \tfrac12\operatorname{tr}
        [(h+v u^\top)^\top R(h+v u^\top)]+r v^\top R v.
$$
所以这是实场 $\sqrt2(h_i+v_i u)$ 及 $L$ 内同一单位轴方向的 $2\sqrt r\,v_i$ 的变换。每作一次 $p$ 的方向微分 $\partial_w$ 还乘 $w^\top R v$，这恰恢复直接接合的一条 $w\to v$ 普通桥。由变换唯一性回到固定半径，在 $\mathbf1$ 的邻域所有积分连续。于是全部非负方向微分均为非负，全正窗时取零步路径即严格正。整函数展开给所称正性。

由[两列独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)，固定负荷 $v$ 后，$F$ 可由系数非负的实稳定多项式在复紧集上一致逼近，见[有号方向的使用](../continuation/ising/rank.md#带符号的内部方向)。亦可直接把两列等次数变量 $p,v$ 改为 $-\mathrm i p,\mathrm i v$ 后作特化。非负方向微分保持稳定，故 $F_k$ 同样成立。在正象限内逼近式的对数 Hessian 非正，由齐次化及实根性。对给定 $p(s,u)$，沿加正列的线段连接到该象限，极限函数处处正，故充分好的逼近式在线段上无零。由[双曲方向沿同一连通分支移动](../../continuity/cone-heat.md#三个实根事实)，齐次化后的实根性传至此点，对数 Hessian 非正。取限即得 (5)。

## 两个新增参数的积分

以下令 $0<y\le x$，$\delta=1/y-1/x$。定义
$$
 \begin{aligned}
      A_0(r)&=r^{\alpha-1}
             \int_{S^{d-1}}\exp(\sqrt{2r}\,a\cdot\theta/x)\,d\sigma_d(\theta),\\
      A_j(r)&=\frac1{(j-1)!}\int_0^r t^{j-1}e^{-\delta t}
                                         A_0(r-t)\,dt\qquad (j\ge1).
 \end{aligned}
$$
令 $C=B^{-1}-I_E/x\succeq0$。则用 $s,u$ 的普通 Lebesgue 测度，有一个与 $j$ 无关的正常数 $c_*$ 使
$$
  C_j^y(\mathbf w)=
       c_*\,y^{-j}\int_{s>|u|^2/2}
           e^{-s/x-C[u,u]/2} A_j(r) F_j(p(s,u))\,ds\,du .           \tag{6}
$$
确实，给增边引入共同实高斯场，$E$ 内用协方差 $B$、均值零，$L$ 内用协方差 $xI_L$、均值 $a$，场与自旋的内积均乘 $\sqrt2$。取 $L$ 内的平方长度一半为 $r$，其密度正比于 $e^{-r/x}A_0(r)$。这给 $j=0$ 的 (6)，其中 $c_*$ 为高斯归一常数及不依赖 $r$ 的因子再除以 $Z_x$。对于 $j>0$，先不除 $Z_x$，按上节再作半径变换。在变换中 $r$ 增加 $t$ 给指数乘 $e^{t v^\top Rv}$，所以用 $y^{-j} A_j$ 代替 $A_0$ 给
$$
       \int_0^\infty \frac{t^{j-1}e^{-t/y}}{y^j(j-1)!}
                         e^{t v^\top R v}\,dt=(1-y v^\top Rv)^{-j}.
$$
此时每一条标记桥的变换正好从 $w^\top R v$ 换成
$w^\top(R^{-1}-y v v^\top)^{-1}v$，真空及实场不变，得 (6)。上述变换在 $\xi_i$ 充分大时绝对收敛，实场的线性指数与全部二次项可被径向衰减支配。回到正的固定半径时，标记的固定条数用时间单纯形控制，实际场按 (4) 至多有 $e^{O(1+\sqrt s)}$ 的增长，故所用有号方向微分亦可取极限。

置
$$
           \lambda=A_{k+1}/A_{k+2},\qquad
           \eta=A_k/A_{k+2}.
$$
有
$$
             \lambda-\delta\ge0,\quad
             \lambda'\le0,\quad \lambda^2+\lambda'=\eta>0 .          \tag{7}
$$
因 $\alpha\ge1$，$A_0$ 递增且对数凹。此处递增包括常数，球面积分项由[单点实根逼近](../../continuity/cone-source.md#单点逼近)作为 $r$ 的函数可写成正系数、非正根多项式的极限。逐次卷积 $e^{-\delta t}\mathbf1_{t>0}$ 保留递增及对数凹。后者也可从
$A_{j+1}(r)/A_j(r)$ 随 $r$ 不减直接看出，因为在积分中
$A_j(r-t)/A_j(r)$ 不减。故 $A_{k+2}'/A_{k+2}=\lambda-\delta$ 非负不增，末式由 $A_j'=A_{j-1}-\delta A_j$。

## 抛物面上的方差界

以 $p=p(s,u)$ 取
$$
 m=\partial_f\log F_k,\qquad
 D=-\partial_f^2\log F_k,\qquad
 H=-\nabla_{s,u}^2\log F_k(p(s,u)).
$$
由 (4) 的仿射性和 (5)，对任意方向 $l$ 有
$$
                D\ge0,\qquad H\succeq0,\qquad
                  |l\cdot\nabla m|^2\le D H[l,l].
$$
令
$$
   d\omega=e^{-V}ds\,du
         = e^{-s/x-C[u,u]/2} A_{k+2}(r) F_k(p(s,u))\,ds\,du .
$$
由 (6)，所需 (2) 恰为
$$
     \boxed{\qquad
         \int(m^2-D)\,d\omega
                 \le\frac{(\int\lambda m\,d\omega)^2}
                          {\int\eta\,d\omega}.
             \qquad}                                                \tag{8}
$$

先限制于抛物面内部的光滑凸紧子域。取
$b=\int m\,d\omega/\int \lambda\,d\omega$，解
$$
         \mathscr L g=m-b\lambda,\qquad
           \mathscr L=-\Delta+\nabla V\cdot\nabla,\qquad
                          \partial_n g=0.
$$
与[抛物面的边界值问题](parabola.md#椭球上的通量)一样，兼容条件由 $b$ 的定义给出，按常数取商后用变分法和椭圆正则性。由于 $r=s-|u|^2/2$，
$$
      V''= H-\lambda' dr\otimes dr+
                    [C+(\lambda-\delta) I_E]_{uu}.
$$
按[矩阵方差界的分部积分](../continuation/ising/gram.md#一个矩阵加权的方差界)取标量情形，即得
$\int(\mathscr Lg)^2\,d\omega\ge\int V''[\nabla g,\nabla g]\,d\omega$，省去 Hessian 模方和非负的边界第二基本形式项。因而
$$
 \begin{aligned}
   \int m^2\,d\omega
      &\ge \int\Big(
         H[\nabla g,\nabla g]+(C+(\lambda-\delta)I_E)[\nabla_u g,\nabla_u g]\\
      &\hspace{47mm}
          -\lambda'(\nabla r\cdot\nabla g-b)^2
                  +b^2\eta\Big)\,d\omega ,\\
   \int m^2\,d\omega
      &=\int\nabla m\cdot\nabla g\,d\omega+b\int\lambda m\,d\omega .
 \end{aligned}
$$
第一行交叉项用
$\int\lambda\mathscr Lg\,d\omega=\int\lambda'\nabla r\cdot\nabla g\,d\omega$，
再用 (7) 配平方。由上述梯度界，第二式右侧至多为
$$
      \left(\int (H[\nabla g,\nabla g]+b^2\eta)\,d\omega\right)^{1/2}
      \left(\int D\,d\omega+
               \frac{(\int\lambda m\,d\omega)^2}{\int\eta\,d\omega}
                                                  \right)^{1/2},
$$
其中第一括号内两项都按 $d\omega$ 积分。结合第一式即得 (8)。可用 $s+1/r$ 的大子水平集穷竭。只须对 (8) 中最终出现的三份量取极限，因 $F_k(m^2-D)=\partial_f^2 F_k$，它们都由 (6) 绝对控制。最后令 $y\downarrow0$ 并用前述连续性，即完成 (2)–(3)。

这也给[非负源处的对数凹性](../fock/arm.md#从零点传至非负源)，该处的齐次化只用 (2)、桥的逐项非负及紧集上的绝对收敛。此处最后一项可将 $y$ 加至 $x$，给每条桥另保留一份起点积分，按总时间不超过点数和步权的指数上界控制，常数允许依赖固定有限图。
