# 部分删回线时，任意路径乘积的漂移只多出两段同点接触

**研究推导，待复核。** 对[改权前的自适应删除](unweighted.md)，以下在任意有限图上同时计算已删量的各阶跳跃与末图的路径乘积。漂移的主要项只须在一条边上多插一个时间，或另加一枚带若干时间的圈。误差项指定两条不同的裸路都到过同一点。这两条裸路允许属于同一条在时间标记处切开的路径。

## 乘子与标记

有限零场铁磁球面图，$N\ge2,\ \kappa=N/2,\ a=1+1/\kappa$，平方半径 $q$。采用[径向变换](erosion.md#变换所有读数)及 $A=(\operatorname{diag}(m)-J)^{-1}$。以下对变换乘子 $\Phi$ 写 $\mathcal I_q(\Phi)$ 表相应的物理读数，即将 $\det L^{-\kappa}\Phi$ 作逆变换，取平方半径 $q$ 后除以同处的径向配分。只用下文的非负裸路乘子及其有限线性组合，在零半径处用连续延拓。

固定非负向量 $F,H$，在矩阵乘积中 $H$ 也表示相应对角阵。考虑有限乘积 $Y$，各因子取
$$
       C_b=F^{\mathsf T} A(HA)^b F\quad(b\ge0),
       \qquad P_n=\operatorname{tr}((HA)^n)\quad(n\ge2).
$$
空乘积也可。$P_n$ 在本页只表圈，和对角行列式区分。把每一枚 $A$ 当作一条有编号的段，记所有段的集合为 $E(Y)$，段数为 $d(Y)$。令 $Y^{+e}$ 在段 $e$ 把 $A$ 换成 $A H A$，故所在因子的下标加一。

定义矩阵
$$
       W_i=\frac{A_{\cdot i}A_{i\cdot}}{A_{ii}},
                 \qquad A^{[i]}=A-W_i .
$$
两矩阵分别给必须到过 $i$ 和必须避开 $i$ 的普通裸路，见[部分与完整删除](erosion.md#和独立整点删除的比较)。若 $e,e'$ 是不同段，记 $Y_{i;e,e'}$ 为同时将这两段的 $A$ 换为 $W_i$ 的乘子，定义
$$
          \mathcal C_i(Y)=\sum_{\{e,e'\}\subset E(Y)}Y_{i;e,e'},
                 \qquad
          \mathcal C(Y)=\sum_i H_i\mathcal C_i(Y).
$$
只含零段或一段时此量为零。由[读数的非负路径展开](unweighted.md#读数的非负路径展开)，在未改权的任意部分删回线程序下，$\mathcal I_q(Y)$ 及 $\mathcal I_q(\mathcal C(Y))$ 都为非负上鞅读数。具体是先将各矩阵乘积按内部位置展开成非负有限和，再逐段比较，同一段在一处至多要求单点到访。

## 条件漂移和带跳量的条件漂移

取[可预测的正比例程序](flow.md#可依历史的程序)，所有点的速率参数固定为 $v_i=H_i$，即在平方半径 $q$ 处以率 $H_i q_i/(Nu_i)$ 按 $K_i(u_i)$ 转移到 $q'$。比例 $0<u_i\le1$ 可预先依已知历史选择，以下的估计与正下界无关。也可用[连续减小的版本](flow.md#连续减小本点半径的版本)。记当前生成元为 $\mathscr L$，定义
$$
 \begin{aligned}
       D(q)&=H\cdot(\mathbf1-q)/N,\qquad
                     \Delta=H\cdot(q-q')/N ,\\
       \mathscr J_j(Y;q)&=\sum_i\frac{H_i q_i}{N u_i}
               \int \Delta^j \mathcal I_{q'}(Y) K_i(u_i;q,dq')
                                      \qquad (j\ge1).
 \end{aligned}
$$
零比例处取右极限，$j=1$ 包含连续变化的贡献。对 $d=d(Y)$ 有
$$
 \boxed{\begin{aligned}
  \left|\mathscr L\mathcal I_q(Y)
                  +a\sum_{e\in E(Y)}\mathcal I_q(Y^{+e})\right|
        &\le C_{d,N}\sum_i H_i q_i\,\mathcal I_q(\mathcal C_i(Y)),\\
  \left|\mathscr J_j(Y;q)
            -\frac{j!(\kappa+1)}{\kappa^j}\mathcal I_q(Y P_{j+1})\right|
        &\le C_{d,j,N}\,\mathcal E_j(Y;q).
 \end{aligned}}                                                      \tag{1}
$$
第二式只用 $j\ge1$，其误差用
$$
 \mathcal E_j(Y;q)=\sum_i H_i
      \mathcal I_q\!\left[
        V_j(i)\sum_{e\in E(Y)}Y_{i;e}
                   +Y\sum_{l=1}^{j-1}\frac{V_l(i)V_{j-l}(i)}{A_{ii}}
                     \right],\qquad
               V_l(i)=[A(HA)^l]_{ii}.
                                                                    \tag{2}
$$
$Y_{i;e}$ 是只要求段 $e$ 到过 $i$ 的版本。下节说明这两个乘子也是非负上鞅读数。两个漂移式的误差分别留在 (1)、(2) 的形式，可以逐项按真实时间控制。

## 单点乘子的正展开

对每个 $i$，固定当次的比例 $u=u_i$，将 $Y$ 的每一枚 $A$ 展开为 $A^{[i]}+W_i$，记恰好选了 $l$ 枚 $W_i$ 的项之和为 $Y_l$，本节省略对 $i$ 的依赖。则
$$
   Y=\sum_{l=0}^d Y_l,\qquad
     \sum_{e}Y_{i;e}=\sum_l lY_l,\qquad
       \mathcal C_i(Y)=\sum_l\binom l2 Y_l .
$$
每一项有非负边强和 $m_k^{-1}$ 的级数，且 $Y_l=A_{ii}^l$ 乘不读 $m_i$ 的函数。由[部分删除 (2)](erosion.md#变换所有读数)，$K_i(u)$ 只给 $Y_l$ 乘 $(1-u)^l$。乘 $q_i/N$ 则使 $Y_l$ 再乘 $(\kappa+l) A_{ii}/\kappa$。所以 $-\mathscr L$ 的点 $i$ 项在变换后为
$$
         H_i A_{ii}\sum_l\frac{\kappa+l}{\kappa}
                     \frac{1-(1-u)^l}{u}Y_l .
$$
取定 $u$ 后先作逆变换得到逐点式，故允许再依半径和历史选 $u$。以 $a l$ 换掉 $Y_l$ 的系数时，$l=0,1$ 完全相同。其余差的绝对值上控为 $C_{d,N}\binom l2$。因 $A_{ii}\mathcal C_i(Y)$ 逐项由 $q_i\mathcal I_q(\mathcal C_i(Y))/N$ 对应的乘子支付，且
$$
              \sum_i H_i A_{ii}\sum_l l Y_l
                    = \sum_{e\in E(Y)}Y^{+e},
$$
得到 (1) 第一式。

同样的正性适用于 (2)。第一项已是普通路径和一条须到过 $i$ 的段的乘积。第二项中，合并 $V_l(i)$ 最后一枚 $A$ 和 $V_{j-l}(i)$ 第一枚 $A$，连同分母 $A_{ii}$ 正好换成一枚 $W_i$。因此 $\mathcal E_j(Y;q)$ 是有限个非负常数乘上鞅读数之和。

## 跳量的生成函数

令 $B=V\setminus\{i\}$，写
$$
 \begin{aligned}
      b_i(m_B)&=J_{ii}+J_{i,B} L_{B,B}^{-1} J_{B,i},\\
      z&=A_{ii}\big[s H_i/\kappa+
                         b_i(m_B-sH_B/\kappa)-b_i(m_B)\big] .
 \end{aligned}
$$
此处 $s$ 是形式变量，$z$ 的常数项为零，各次系数有非负展开。带 $e^{s\Delta}$ 作一次 $K_i(u)$ 更新，变换乘子恰为
$$
   \boxed{\quad
     \widehat{\int e^{s\Delta}\mathcal I_{q'}(Y)K_i(u;q,dq')}
                 =\sum_{l=0}^d
                          (1-u)^l(1-u z)^{-\kappa-l} Y_l .
             \quad}                                                 \tag{3}
$$
说明两次位移的次序。先将初始半径上的 $e^{s H\cdot q/N}$ 并入变换，用 $n=m-sH/\kappa$。$K_i(u)$ 将 $n_i$ 改为 $n_i+u(n_i-b_i(n_B))/(1-u)$，再因末半径上的 $e^{-s H\cdot q'/N}$ 把所有坐标加回 $sH/\kappa$。相对于原 $m$，最后只给 $m_i$ 加上
$$
                 \frac{u}{1-u}\frac{1-z}{A_{ii}}.
$$
所以每一枚 $A_{ii}$ 变为原来的 $(1-u)/(1-u z)$。在[单点变换 (1)](erosion.md#变换所有读数)中把两次位移后的配分比也带上，先改 $n_i$ 给行列式乘 $1/(1-u)$，末次总行列式相对原 $m$ 的倍数为 $(1-u z)/(1-u)$，两者合成 $(1-u z)^{-\kappa}$，即得 (3)。可先取充分大的 $m$、充分小的 $s$ 及 $u<1$，极限 $u=1$ 逐阶成立。

因 $Y_l z^p$ 关于本点恰带 $A_{ii}^{l+p}$，从 (3) 取 $j$ 阶后再乘 $H_i q_i/(Nu)$，所得乘子为
$$
       j!H_i A_{ii}
       \sum_{\substack{0\le l\le d\\1\le p\le j}}
         \frac{(\kappa+l)_{p+1}}{\kappa p!}
                (1-u)^l u^{p-1}Y_l [s^j]z^p .                       \tag{4}
$$
上升阶乘中的最后一项来自乘 $q_i$。各固定阶在 $u\downarrow0$ 时有极限，直接由[本点连续减小](flow.md#连续减小本点半径的版本)的跳跃分解也给此极限。

另一方面，按 $m-sH/\kappa$ 的逆阵展开，
$$
          \frac1{1-z}=\frac{[(L-sH/\kappa)^{-1}]_{ii}}{A_{ii}}
             =1+\sum_{j\ge1}\frac{s^j}{\kappa^j}
                                  \frac{V_j(i)}{A_{ii}} .
$$
把 (4) 的系数全部换成 $\kappa+1$，则求和后得到
$j!(\kappa+1)H_i Y V_j(i)/\kappa^j$。求和于 $i$ 恰是 (1) 第二式主项。原系数在 $l=0,p=1$ 已等于 $\kappa+1$。对 $l\ge1$，用 $\sum_{l\ge1}Y_l\preceq\sum_eY_{i;e}$ 及上式即得 (2) 第一份误差，$\preceq$ 表非负级数逐项比较。对 $p\ge2$，用
$$
        \sum_{p\ge2} z^p\ \preceq\
                     \left(\frac z{1-z}\right)^2
$$
取 $s^j$ 系数即给第二份误差。乘回真空配分，各处的非负级数比较都可逐项取逆变换。这证明了 (1)。
