# 同一内窗的磁根在多个外层上的响应

**研究推导，待复核。** 固定有限 $N\ge3$，三维最近邻零场球面，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限 $\pi$。假设 W。沿[三层相乘](../duplicate/cocycle.md#结论)的共同子列，取任意固定批二进尺度
$$
                      r\ll s_1\ll\cdots\ll s_k ,
$$
均为 $3/2<\rho<2$ 的宽二荷纪录。假定除最外一层外，每层的磁核极限有[向外正则半径](../blocktilt/horizon.md#结论)。以下的尺度和窗都随格距变。写
$$
   d_t=b_t/g_t,\qquad
   \theta_i=\lim d_{s_i}/d_r,\qquad m_i=1-\theta_i,\qquad m_0=0 .
$$
用[内端的单位](halo.md#归一化)，$\zeta=z/\sqrt{g_r}$，$K=G/g_r$，$B$ 为两对同号腿的四阶亏损。内窗 $b$ 取 $Q_r$ 内任一固定有界概率密度的格胞权。外窗 $W_i$ 为 $s_i$ 级固定非负有界壳窗，按 $K(b,W_i)=1$ 归一。也可各取同一壳上有限个这样的窗。取
$$
  Z(p)=\pi e^{\zeta_p+\bar\zeta_b},\qquad
  H_p(U,V)=-\partial_U\partial_V\log Z(p),\qquad
       D=B(b,b;b,b)=H_0(b,b)>0 .
$$
内窗自身的磁亏损按实际值计。若有限格距下 $D=0$，单窗根表平方和为零而方差非零，与该格距的有界支撑矛盾。

## 不同半径的正交增量

对 $1\le i,j\le k$，
$$
  \boxed{\quad H_0(W_i,W_j)=B(W_i,W_j;b,b)
                        \longrightarrow m_{\min(i,j)} .\quad}       \tag{1}
$$
于是 $0=m_0\le m_1\le\cdots\le m_k\le1$。取共同子列使
$$
      c_i=\lim B(W_i,b;b,b)/\sqrt D,\qquad c_0=0 .
$$
这些数都非负。则
$$
   \boxed{\qquad
         \sum_{i=1}^k\frac{(c_i-c_{i-1})^2}{m_i-m_{i-1}}
                   \le\sum_{\alpha>0} n_\alpha\alpha^2\le1 .
         \qquad}                                                     \tag{2}
$$
分母为零即要求分子为零，相应项取零。右边是内窗**可见**磁根占据的平方和，$\alpha$ 遍历 $Z(x b/\sqrt D)$ 的正倒根（根模倒数）的非零逐项极限，$n_\alpha$ 为重数。它们的平方和在每个格距均为一。允许所有质量逃向零。

特别地，若可选一组稠密的 $m_i$ 并同时取极限，则 $c$ 是 $m$ 的单值函数，在 $[0,1]$ 上有绝对连续延拓，且 $\int_0^1 |c'|^2\le1$。事实上取逐次加密的有限分划，补入零点，最右端以后作常数延拓。各折线的导数由 (2) 在二阶空间有界，按弱收敛并用区间积分恢复各个已取值即可。这里不要求 $c$ 单调。

## 两个外层的混合系数

对 $i<j$，用 $\lambda_p(i,j)$ 表[未放大的三层式](../duplicate/cocycle.md#结论)中同号 $p$ 阶系数的极限，零阶为一。写 $\lambda_p(0,i)$ 时内层为 $r$。对固定非负整数 $a,d$ 有
$$
    \lim\frac{\pi[\zeta_{W_i}^a\zeta_{W_j}^d\bar\zeta_b^{\,a+d}]}
                  {(a+d)!}
            =\lambda_{a+d}(0,i)\lambda_d(i,j).
                                                                    \tag{3}
$$
确实以 $s_i$ 为中层，在所引 (2) 取 $d$ 枚外腿、$a+d$ 枚内腿和 $a$ 枚同一外荷号的中层普通腿。普通腿间没有收缩。中层普通窗取为 $g_{s_i}W_i/g_r$，它的格胞密度一致有界。外标签用 $\sqrt{g_{s_i}} z_{W_j}/g_r$，内标签用 $\bar z_b/\sqrt{g_{s_i}}$，故全部缩放正好相消。每份 Wick 配对在本文归一下值一，相位在等式两侧相同。用根势代替与 $b$ 的实际配对只差 $1+o(1)$。

由[二阶的识别](../blocktilt/pairwise.md#结论)有 $\lambda_2(0,i)=\theta_i$。故 $a=d=1$ 给 (1) 的异层式。同层壳窗及其和有相同的归一二阶系数，故同层按极化也成立。$H_0$ 半正定，见[两对变量的正性](../summable/average.md#两对变量的正性)。令 $W_0=0$，则 $W_i-W_{i-1}$ 关于这个半内积渐近互相正交，平方范数极限为 $m_i-m_{i-1}$，从而得到次序和 (2) 中只用一作上界的版本。

## 每枚根的版本

在有限格距写
$$
  L_i(x)=\partial_{W_i}\log Z(x b/\sqrt D)
                =\int_{[0,1]}\frac{d\nu_i(t)}{1+x t},\qquad x\ge0 .
$$
这是[单腿的留数式](../frame/slope.md#一元留数的两次用法)。$\nu_i$ 是概率，正支撑属于同一个内窗倒根表。沿共同子列取弱极限 $\nu_i^*$，置 $\nu_0^*=0$。每份极限在正轴上只取上述 $\alpha$，此外可有零位质量。对任意实表 $h$，满足 $h(0)=0$ 且 $\sum_{\alpha>0} n_\alpha h(\alpha)^2<\infty$，有
$$
 \boxed{\quad
       \sum_{i=1}^k
         \frac{\left(\int h\,d(\nu_i^*-\nu_{i-1}^*)\right)^2}
                          {m_i-m_{i-1}}
                    \le\sum_{\alpha>0} n_\alpha h(\alpha)^2 .
           \quad}                                                   \tag{4}
$$
取 $h(t)=t$ 就是 (2)，因为 $-L_i'(0)=B(W_i,b;b,b)/\sqrt D$。取 $h(t)=x t/(1+x t)$ 则直接给极点单位实场的非线性响应。此时 $L_i(x)$ 是沿 $2\sqrt{x/\sqrt D}\,\Re\zeta_b$ 场的外腿磁化除以线性预报，由两荷反向伸缩得到。

证明只在每一条**有号**方向 $U=\sum_i u_i W_i$ 上用一次三元行列式。对任意固定格距及有限多项式逼近，
$$
       Z(x b/\sqrt D+y U)=\det(I+x A+y C),
                 \qquad A\succeq0,\quad C=C^\top .                  \tag{5}
$$
等号指归一后的逼近式。说明为何有号方向可用。固定非负第二源，第一源是非负系数实稳定多项式。先把 $b/\sqrt D$ 换成每个有关位置都严格正的列 $a$，沿 $a\pm\delta U$ 两条非负方向作[确定行列式](../axispair/spike.md#由同轴恢复两轴)。改回 $a,U$ 即得。让 $a\to b/\sqrt D$，矩阵大小可用多项式总次固定，两个矩阵的平方迹在原点由相应对数二阶导数确定，取收敛子列即可。有限体积和多项式逼近都只需在固定格距取极限。

记 $\Pi_I$ 为 $A$ 在一份正区间 $I$ 上的正交谱投影。则在 $U$ 方向的对数导数中，该区间上各分式的总权为 $\operatorname{tr}(\Pi_I C)$。对有限个互不相交的正区间，
$$
       \sum_I\frac{|\operatorname{tr}(\Pi_I C)|^2}
                     {\operatorname{rank}\Pi_I}
          \le\operatorname{tr}(C^2)=H_0(U,U)
$$
在逼近上成立。取区间分别包住任意有限批非零极限值 $\alpha$，边界避开全部相应倒根。通过逼近时分式的总权可在该区间的对应极点外沿小围道积分 $-L(x)/x$ 得到，这里的 $L$ 是相应对数导数，其余常数项在围道外。也可逐个非负 $W_i$ 单独用概率表弱收敛再作线性组合。取格距极限并放开所选有限批得
$$
       \sum_{\alpha>0}\frac{|\sum_i u_i\nu_i^*\{\alpha\}|^2}{n_\alpha}
             \le\sum_{i,j}u_i u_j m_{\min(i,j)} .
$$
把 $\sum u_i W_i$ 写成任意的增量线性组合，按二阶对偶即得 (4)。不要求为所有外壳找同一张行列式。

同层两窗之差的右侧为零。因此两窗的 $\nu_i^*$ 相同，包括零位的质量。若 $b$ 在 $O(r)$ 内平移，外窗可相反平移，归一配对值改变 $o(1)$。新旧外窗及其和的二阶系数仍相同，由[重叠窗的识别](../duplicate/anchor.md#结论)或在原壳上用任意高度有界的变动窗。故极限谱权也不因这份平移改变。

## 在较近的壳上先加正源

固定 $i$，置 $P(x)=\lim Z(x W_i)$，$\theta_{ii}=1$，$\theta_{ij}=\lim d_{s_j}/d_{s_i}$（$j>i$）。对 $i\le j\le l\le k$，有
$$
 \boxed{\quad
       H_{x W_i}(W_j,W_l)
          \longrightarrow
       h_j(x)=\left(\frac{P'}P\right)^2-
                            \theta_{ij}\frac{P''}P
                          \qquad(x\ge0).
       \quad}                                                      \tag{6}
$$
各阶导数在每个固定紧区间也收敛。故增量仍然正交，$j>i$ 的第 $j$ 份平方和为 $(\theta_{i,j-1}-\theta_{ij})P''/P$。这个版本在 $\theta_i=0$ 时也无须对荷比取商。

先只在配分上读导数。一次插入任意 $W_j$ 得 $P'$，由 (3) 的 $d=1$ 项。二次插入 $W_j,W_l$ 得 $\theta_{ij} P''$。若 $j=i$，再取一次 $x$ 导数即可。若 $j>i$，在 (3) 中把远窗改为 $W_j,W_l$ 的非负和后极化。所引三层式只需远窗在每个固定中层盒内根势渐近为常数，故可用于该和。中层向外的二阶混合系数由 (1) 在新内端 $s_i$ 上使用，给 $\theta_{ij}$。固定阶过渡到整个函数，只需各个系数均受相应指数的系数控制，由[固定反号源上的同号比较](../frame/orient.md#同号端撤场)逐次加腿即可。这证明 (6)。

例如记 $Q_j(x)$ 为 $H_{x W_i}(b,W_j)/\sqrt D$ 在固定 $x$ 的任一共同子列极限。则
$$
 \frac{Q_i(x)^2}{h_i(x)}
      +\sum_{j=i+1}^k
          \frac{(Q_j(x)-Q_{j-1}(x))^2}{h_j(x)-h_{j-1}(x)}
          \le1.                                                     \tag{7}
$$
事实上 $H_{x W_i}$ 半正定，因为固定非负第二源后的第一源在正点的对数 Hessian 非正。直接取 (5) 中第一列为 $W_i$，第二列为任意实方向，所得平方型为
$\operatorname{tr}(((I+xA)^{-1/2}C(I+xA)^{-1/2})^2)$，至多为原平方型。故 $H_{xW_i}(b,b)\le D$，各 $Q_j(x)$ 的极限可取，(7) 即为对应的正交投影界。若 $P$ 的负实根乘积分解不含一次指数，$P'/P\to0$，故此处所有 $Q_j(x)$ 都在先送格距、再送 $x\to\infty$ 后消失。
