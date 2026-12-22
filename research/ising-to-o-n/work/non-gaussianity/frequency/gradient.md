# 牛顿平台上不能同时略去条件角图差和边接触

**研究推导，待复核。** 用[二荷额外二点](tensor.md)的 W 和牛顿平台。每个固定格距先取足够大偶周期图；以下涉及整幅条件图的量，取热力学下极限即可，不要求条件角律在无穷图上唯一。

## 同时加入任意固定乘法项

记 $f\ge0$ 为非零光滑紧支窗，$p=G*f$，$G(x)=1/|x|$。用[有限图的条件变量](conditional.md#有限图)，把有限图上的磁权取为
$f_i^*=f(i/R)/(R^3\sqrt{g_R})$。取任意实光滑紧支 $\phi,v$，格点值记为
$\phi_i=\phi(i/R),\ v_i^\#=v(i/R)/m_R,\ m_R=R^3 b_R$。
用
$$
       I_R(\phi,v)=E[\eta(\phi,v^\#)^{\mathsf T}D\,\eta(\phi,v^\#)],
       \qquad
       P_R(\phi)=\tfrac12\sum_{ij}k_{ij}(\phi_i-\phi_j)^2 E Q_{ij}.
$$
注意 $D$ 是[条件四腿差](../insert/excess.md#差矩阵)，$P_R$ 是近邻接触。则
$$
  \boxed{\qquad
       \liminf_R [ I_R(\phi,v)+P_R(\phi)]
                       \ \ge\ \frac1{4\pi}\int p^2|\nabla\phi|^2 .
       \qquad}                                                      \tag{1}
$$
右边与 $v$ 无关。特别地即使 $v$ 选为使 $\widehat W$ 对每个固定宏观线性磁窗的配对趋零，仍有这个下界。它只约束含梯度的测试，并不反驳只含乘法的[零场重插条件](../insert/conditional.md#只留一块条件角变量)。

为证此式，取光滑磁窗 $g$，按格点单位代入[两次旋转 (2)](conditional.md#有限图)。由[全色磁链](../polar/all.md#恢复全部含磁腿的词)，
$$
 \begin{aligned}
    E[\widehat W Y(g)]
       &\to \int \phi p g+\alpha(vp,g)_G ,\\
    E[W_X W_Z]-P_R(\phi)
       &\to \int \phi^2 f p+2\alpha\int \phi v p^2
                                      +\alpha^2(vp,vp)_G .
 \end{aligned}
$$
最后一项中两磁腿的颜色不同，必须按 $X,Y,Z$ 的次序连起来。取 $L=-\Delta/(4\pi)$ 和 $g=L(\phi p)+\alpha v p$，第一行就是 $(g,g)_G$，故 $\liminf E\widehat W^2\ge(g,g)_G$，包括 $g=0$ 的情形。把
$$
      (L(\phi p),L(\phi p))_G
                =\int \phi^2 fp+\frac1{4\pi}\int p^2|\nabla\phi|^2
$$
代回[差的恒等式 (1)](conditional.md#有限图)即得 (1)。$p$ 在紧集上有严格正下界，故取 $v=-L(\phi p)/(\alpha p)$ 也合法。

## 只用二荷单位支付接触

对有界 $R b_R$ 的这条平台，有
$$
       \limsup_R P_R(\phi)
              \le C_N\alpha\,(\limsup_R R b_R)
                                      \int p^2|\nabla\phi|^2 .        \tag{2}
$$
确实 $Q_{ij}$ 的无条件均值由[邻点移腿 (2)](../twoplane/current.md#移动单个实标签)至多为 $C_N E Q_{ii}$。又
$$
          \frac1{m_R}\sum_i w(i/R)E Q_{ii}\to \alpha\int w p^2
$$
对任意光滑紧支 $w$ 成立，由单个 $XZ$ 二次标签给出。展开相邻的 $\phi_i-\phi_j$ 到一阶，余项用增厚紧集的一枚非负窗控制。最后 $m_R/R^2=R b_R$，即得 (2)。有界性本身也可用[时间预算 (2)](../twoplane/budget.md#包络和磁化率)在纪录上得到。

所以若 $R b_R\to0$，则对每个非零 $\phi$，
$$
       \inf_{v\in C_c^\infty}\liminf_R I_R(\phi,v)
                        \ge\frac1{4\pi}\int p^2|\nabla\phi|^2>0 .
$$
先对固定 $v$ 取格距极限，未将下确界放入格点测度中。若只用 $v=0$，还能在格距上控制许多方向，见[变尺度窗口](scale.md)。
