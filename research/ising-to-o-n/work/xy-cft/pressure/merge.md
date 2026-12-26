# 横向开簇合并时的角能量恒等式

**有限图推导，待复核。** 取任意有限铁磁 XY 图，耦合 $J_{ij}\ge0$，非负第一轴纵场 $h$，不要求场强或总场有界。沿用[两层横向簇](../amplitude/ward.md)的条件抽样。下文把[逐簇散度](../../embedding/association/growth.md#逐簇散度)用于有限正场，在平均前保留两枚端的接触量。由角度分部积分得到只含非负量的曲率分解。

## 合并公式

写
$$
   X_i=a_i\sigma_i,\quad Y_i=r_i\tau_i,\quad
   a_i=\cos t_i,\quad r_i=\sin t_i,\qquad 0\le t_i\le\pi/2,
   \qquad x_i=\mathbb E[X_i\mid t].
$$
给定 $t$ 后两色符号独立，$x_i\ge0$，横色为无场 Ising，耦合 $J_{ij}r_i r_j$。取它的 Edwards–Sokal 开边。对每一开簇 $C$、任意确定的非负标签表 $f$ 写
$$
       F_C=\sum_{i\in C} f_i r_i,\qquad
       x_f(C)=\sum_{i\in C} f_i x_i,\qquad
       H_C=\sum_{i\in C} h_i r_i .
$$
给定一组标签表 $\mathbf f=(f^1,\ldots,f^n)$，把对应量写成向量 $\mathbf F_C,\mathbf x(C)$。对不同簇 $C,D$ 定义对称权
$$
             R_{CD}=\sum_{i\in C,\,j\in D} J_{ij}(x_i r_j+r_i x_j).
$$
则对任一连续可微函数 $\Phi$ 且 $\Phi(0)=0$，
$$
 \boxed{\begin{aligned}
   \mathbb E\sum_C H_C \Phi(\mathbf F_C)
   ={}&\mathbb E\sum_C \mathbf x(C)\cdot\nabla\Phi(\mathbf F_C)\\
     &+\mathbb E\sum_{\{C,D\}} R_{CD}
         \big[\Phi(\mathbf F_C+\mathbf F_D)
                     -\Phi(\mathbf F_C)-\Phi(\mathbf F_D)\big].
 \end{aligned}}                                                      \tag{1}
$$
右端按无序簇对求和。线性 $\Phi$ 给全局 Ward 恒等式 $K_h(f,h)=m_f$，其中 $K_h(i,j)=\mathbb E Y_iY_j$、$m_i=\mathbb E X_i$。二次函数 $\Phi=F G$ 给
$$
   \mathbb E\sum_C H_C F_C G_C
      =\mathbb E\sum_C [x_f(C)G_C+x_g(C)F_C]
          +\mathbb E\sum_{C\ne D} R_{CD} F_C G_D .                  \tag{2}
$$
最后一和用有序对。特别取 $g=h$，左边就是按 $H_C F_C$ 取簇时再读一次场接触量的未归一值。第一项受 $C m_f$ 控制，常数在加权度和场强有界时统一，见下文。

### 角度微分

记 $M_i=x_i/a_i$。将横色符号求和，每条开边权为 $2\sinh k$，每条闭边权为 $e^{-k}$，$k=J_{ij}r_i r_j$，再乘每簇因子二。以此权乘上纵色配分，在 $t_i$ 上对 $M_i\Phi(\mathbf F_{C(i)})$ 分部积分，$C(i)$ 表 $i$ 所属的簇。$a_i=0$ 的端点 $M_i=0$，而 $r_i=0$ 时只有孤点项可能保留，$\Phi(0)=0$。因此两端没有通量。开边权的导数可直接用未归一权计算。

微分 $\Phi$ 给 (1) 的梯度项。微分纵色配分及 $M_i$ 的乘积，对数分母取消后给
$$
      -r_i\left(h_i+\sum_j J_{ij}x_j\right)
                           \Phi(\mathbf F_{C(i)}).
$$
微分横色在 $ij$ 边还给 $J_{ij}x_i r_j\Phi(\mathbf F_{C(i)})$ 乘以开边的 $\coth k$ 或闭边的 $-1$。将每条边两个端点合并。

* 若 $C(i)\ne C(j)$，边必闭，贡献是
  $-J_{ij}(x_i r_j+r_i x_j)[\Phi(\mathbf F_{C(i)})+\Phi(\mathbf F_{C(j)})]$。
* 若同簇，提出 $J_{ij}(x_i r_j+r_i x_j)\Phi(\mathbf F_{C(i)})$ 后，开边系数为 $2/(e^{2k}-1)$，闭边系数为 $-2$。若去掉这条边两端仍连通，开闭权比为 $e^{2k}-1$，两项抵消。否则只剩开边项，开闭权比为 $(e^{2k}-1)/2$。改为闭边后恰得 $\Phi(\mathbf F_C+\mathbf F_D)$ 那一项，$C,D$ 为分裂后的两簇。

求和并移项即证 (1)。零权边可先省去。对 (2) 后的首项比较，例如
$$
       \mathbb E[x_i H_{C(i)}]\le\mathbb E H_{C(i)}
                 \le(\mathbb E r_i)^{-1}\mathbb E[r_i H_{C(i)}]
                 =m_i/(\mathbb E r_i)
$$
用[横振幅与开边的正关联](../arm/cluster.md#单窗与任意远端)。加权度及场强有界时 $\mathbb E r_i$ 一致有正下界。交换 $f,h$ 也得到另一项。

## 以场接触比例作电势

令 $h=u+v$，不要求两端不交。写 $U_C,V_C$ 为相应的簇量，$p_C=U_C/H_C$，$H_C=0$ 时可任取 $p_C\in[0,1]$。有
$$
 \boxed{\begin{aligned}
 T=K_h(u,v)
   ={}&\mathbb E\sum_C
      \big[x_u(C)(1-p_C)^2+x_v(C)p_C^2\big]\\
     &+\mathbb E\sum_{\{C,D\}} R_{CD}
                  \frac{H_C H_D}{H_C+H_D}(p_C-p_D)^2 .
 \end{aligned}}                                                      \tag{3}
$$
分式的分母为零则取零。确实用 $\Phi=UV/(U+V)$，可先在分母加 $\epsilon$ 再令 $\epsilon\downarrow0$，函数及一阶导数有界于所用区域。$H_C=0$ 时该簇没有任何场标签，梯度项为零。合并差为两点带权方差，左侧是 $\mathbb E\sum_C U_C V_C=T$。

更一般地，若 $L$ 是 $[0,1]$ 上可微凹函数，$L(0)=L(1)=0$，则 (1) 中取 $\Phi=H L(p)$ 后两项也各自非负。梯度的两坐标是 $L(p)+(1-p)L'(p)$ 与 $L(p)-p L'(p)$，合并差为凹性亏损。取光滑凹逼近还可用 $L(p)=\min((1-z)p,z(1-p))$，$0<z<1$。令 $B_C=U_C-zH_C$，则

$$
 \begin{aligned}
   &\mathbb E\sum_C H_C\min((1-z)U_C,z V_C)\\
   &\quad=\mathbb E\sum_C
        \left[(1-z)x_u(C)\mathbf1_{B_C\le0}
                        +z x_v(C)\mathbf1_{B_C>0}\right]\\
   &\qquad+\mathbb E\sum_{C,D} R_{CD}
                \min((B_C)_+,(-B_D)_+).
 \end{aligned}                                                       \tag{4}
$$
末行只数 $B_C>0>B_D$ 的有序对。确实合并差是两簇的 $B$ 异号时较小的绝对值。每个固定簇表上 $B_C=0$ 除零测集外只在 $u=z h$ 逐点成立时发生，左右两个梯度的贡献相同。相应近似可先平滑 $L$ 并减去端点插值，再用 $(H+\epsilon)L(U/(H+\epsilon))$ 趋近。

## 局部权值

(3) 中不同簇的每一条普通边 $ij$ 的系数 $\mathfrak c_{ij}$ 满足
$$
               \mathbb E\mathfrak c_{ij}\le 2J_{ij}m_i m_j.           \tag{5}
$$
确实同簇时取零，异簇时分别用调和权不超过 $H_{C(i)}$ 和 $H_{C(j)}$。有
$$
      \mathbb E[x_i r_j H_{C(j)}]\le
                   \mathbb E[x_i]\,\mathbb E[r_j H_{C(j)}]=m_i m_j
$$
因为 $x_i$ 随全体横振幅不增，$r_j H_{C(j)}$ 随横振幅及开边不减。另一项同理。

将 (2) 与 (3) 的簇合并在每条边上都改回开边，还能保留原簇中边的几何位置。只对开边 $e=ij$ 是所在簇 $A$ 的桥时，记拆去它得到的簇为 $C,D$，$i\in C,j\in D$，并置
$$
        \lambda_e=\frac{2J_{ij}(x_i r_j+r_i x_j)}
                                  {e^{2J_{ij}r_i r_j}-1}.
$$

因此 (3) 第二行就是
$$
      \mathbb E\sum_A\sum_{\substack{e\text{ 为 }A\text{ 的桥}}}
              \lambda_e\frac{H_C H_D}{H_A}(p_C-p_D)^2 .
$$
(2) 的末项是
$$
      \mathbb E\sum_A\sum_{\substack{e\text{ 为 }A\text{ 的桥}}}
                       \lambda_e(F_C G_D+F_D G_C).
$$
两式只用上文同一个开闭比，尤其不计落在环上的边。

### 接触量与桥长

设 $K_h(f,g)>0$。按 $F_A G_A/K_h(f,g)$ 的密度取一簇 $A$ 及开边图，然后独立按 $f_i r_i/F_A$ 与 $g_j r_j/G_A$ 取两枚标点 $i,j\in A$，记该概率下的期望为 $\mathbb E_{fg}$。由 (2) 得
$$
 \boxed{\qquad
      \mathbb E_{fg} H_A
        =\mathbb E_{fg}
             \left[\frac{x_i}{r_i}+\frac{x_j}{r_j}
                     +\sum_{e:\,i,j\text{ 被 }e\text{ 分开}}\lambda_e\right].
 \qquad}                                                           \tag{6}
$$
给定 $A$ 后，右侧所计各桥是连接两枚标记的**每一条路**都必须经过的边。该式不要求挑选特定的一条连接。

相比[两色标记](../winding/drift.md)的角能量，这里的电势是同一张真实横向开簇内两种场接触的比例。式 (5) 不能直接用于任意确定的试验电势，因为尚无最小能量结论。(6) 把大接触量的平均改写为加权桥长，尚未从中取得无标记贯穿所需的界。
