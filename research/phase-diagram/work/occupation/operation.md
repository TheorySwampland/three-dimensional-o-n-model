# 远盒局部降键与桥扣量的实际响应

研究推导，待复核。取[镜面到达](mirror.md)的三维最近邻临界零场模型，$N\ge3$，三个合格半径 $s,t,R$，两个外端 $x,x'$，观测胞 $D$。允许合点。写
$$
    Q=b_R/b_s,\qquad \Delta=b_R^2/(b_s b_t),\qquad
     m_t=t^3 b_t,\qquad \kappa=N/2.
$$
下面的比较都先固定几何与改键强度，再取充分大偶周期的热力学上下限。用原图 $G_0(x,x')=\langle z_x\bar z_{x'}\rangle$ 归一。

## 两个可实际执行的随机改变

在周期图上从全一平方半径开始，记当前平方半径为 $q$、当前真实标量键为 $J$。$G(q,J)$ 仍带实际外腿。下列跳跃每次从全部半径的平方中扣除整条真桥对应的实际时间，桥的率使用未除桥质量的非负测度，计时规范为[普通复桥](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)。

* 选定各点 $i\in D$，按率测度 $\kappa\,d\mu_{ii}^{q,J}$ 抽取根闭迹。边保持原值。记运行 $\lambda\ge0$ 后的随机读数为 $G_\lambda^0$。
* 给至少一个端点在 $D$ 内的每条无向边 $ij$ 一只钟，令这些边的强度从 $\beta_*$ 以速度一连续降到 $\beta_*-\delta$，$0\le\delta\le\beta_*/2$。在各边同时以率测度
  $$
               (N/4)\,d\mu^{q,J}_{e_i+e_j,e_i+e_j}
  $$
  抽桥。这里 $e_i$ 是点窗。记终图读数为 $G_\delta^1$。

两个试验均不重抽整个外部，末图内所有分量仍使用同一平方半径表和同一组标量边。设
$$
               D_a(v)=1-\mathbb E G_v^a(x,x')/G_0(x,x')
                                     \qquad(a=0,1).
$$
对 $D_0$ 不限剂量，对 $D_1$ 取所列温差。则
$$
 \boxed{\qquad
    c\Delta\min\{1,v m_t\}\ \le\ D_a(v)\
       \le C\min\{Q,v m_t\Delta\}.
       \qquad}                                                     \tag{1}
$$
$t\asymp R$ 时两端可比。此时在实际终图的平均下，局部扰动造成的相对下降量在 $v\asymp1/m_R$ 达到 $Q$ 阶，之后也不超过该阶。若 $t/R$ 很小，(1) 仍在 $v\le1/m_t$ 给出匹配上下界。

## 精确的损失因子

对原图归一的 $x\to x'$ 桥，记 $T_i$ 为实际时间、$n_{ij}$ 为该无向边总步数，$E_D$ 为第二个试验的边集，$d_D(i)$ 为其在 $i$ 处的度。由[根闭迹的时间衰减 (6)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#时间衰减)及[连续改边和跳桥 (3)](../contraction/partition.md#连续降边和整条桥的跳跃)，
$$
 \begin{aligned}
      1-D_0(\lambda)
          &=\mathbb E_{xx'} e^{-\lambda T_D},\\
      1-D_1(\delta)
          &=\mathbb E_{xx'}\left[
             e^{-(\delta/2)\sum_i d_D(i)T_i}
                 (1-\delta/\beta_*)^{\sum_{ij\in E_D}n_{ij}}\right].
 \end{aligned}                                                     \tag{2}
$$
第二式是多个固定生成元之和。对任意保留步列与时间的原桥测试，微分后只乘相应确定性费率之和，故逐时乘回逆因子即可，也可先截断步数。各边采用 $\psi=\sqrt N(e_i+e_j)/2$，对角时间费率为每个端点 $1/2$。由于 $\sum_{E_D}n_{ij}$ 在 $L_D$ 与 $2L_D$ 之间、所收时间至多为固定一层放大胞的 $6T_{D^+}$，(1) 由[镜面与真桥矩 (2)、(5)](mirror.md#在到达事件上比较占时)得到。放大胞与两端距离仍为 $R$ 阶，有限小半径可直接用局部常数。

特别在第二个试验中仅保留降键的显式步数因子，其平均损失也在 (1) 的两界之间。这个读数可与真实降键分开比较。

## 原记录的退火损失

给定原图中一维或二维活动块的投影长度，保持其分布，用同一 $E_D$ 作确定性降键，按[留盒开路 (3)](../percolation/step.md#单边的费用)的原记录方法求条件二点，再对原表平均。以复二点规范记结果为 $\bar G_\delta$。则
$$
        0\le 1-\bar G_\delta/G_0
          \le 1-\mathbb E_{xx'}(1-\delta/\beta_*)^{\sum_{E_D}n_{ij}}
          \le C\min\{Q,\delta\,t^3 b_R^2/b_s\}.                    \tag{3}
$$
该处的逐步保留系数对任意两枚指定点端成立，展开条件图后逐条保留步列，再平均接回原桥。非负性来自冻结图的 Griffiths 或 Ginibre。特别将整个胞从冻结图删去，对任意与两端均相隔 $R$ 阶的胞，损失至多为 $C Q$，直接只留未触及该胞的桥。若使用全格冻结自由图，先在充分大周期图上另删远壁以外的边，原桥触远壁的误差由[触面式 (6)](../../../ising-to-o-n/work/continuity/real-wick.md#反射图和二阶球谐)在固定两端后趋于零，最后用条件图自由极限。

## 真实温度的余项

与 (2) 中第二项同样的降键，但固定全一半径，记所得真实二点为 $G_\delta^{\rm real}$。对当前图 $J$ 记
$$
    U(q;J)=\sum_{ij\in E_D}\langle s_i\cdot s_j\rangle_{q,J}
$$
包含半径。对归一原桥 $\Gamma$ 有
$$
   \frac{G_\delta^{\rm real}}{G_0}
    =\mathbb E_{xx'}\exp\left[
       -\log\frac{\beta_*}{\beta_*-\delta}\sum_{ij\in E_D}n_{ij}
        +\int_0^\delta
          \big\{U(\mathbf1;J_v)-U(\mathbf1-T;J_v)\big\}\,dv
                      \right],\qquad
   J_v=J_0-v\mathbf1_{E_D}.
                                                                    \tag{4}
$$
这由[实际时间密度 (4)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)直接除得。特别有限图的初始降幅为
$$
   -\left.\partial_\delta\log G_\delta^{\rm real}\right|_0
       =\beta_*^{-1}\mathbb E_{xx'}\sum_{ij\in E_D}n_{ij}
            -\mathbb E_{xx'}[U(\mathbf1;J_0)-U(\mathbf1-T;J_0)] .
$$
第一项已在上下两侧同为 $t^3 b_R^2/b_s$ 阶。第二项能抵掉第一项，例如 $x=x'$ 时真实读数恒定。要取得实际热响应的严格下界必须使用非合点的几何，控制抵消后的差。(1) 给出的下界不能直接转作 (3) 或 (4) 的下界。
