# 以一枚单态热标的磁近似识别上升的真实质量

**条件推导，待复核。** 三维最近邻自由 XY，设临界标准柱曲率一致有界。用[热标尺度](../thermal/block.md#先对近热对求和温度单位的上指数可取任意小于二的数) $T_R=R^3p_R$、$d_0<2$ 和临界磁尺度 $v_R^2=X_R/R^3$。每方向逆温为 $\beta_R(t)=\beta_\chi-t/T_R$。在同一条[质量连续列](../thermal/rate.md#同一升温列的真实质量)上，$\mu_R(t)=R m(\beta_R(t))\to\mu(t)$。$M(t)$ 表普通磁场可见质量。以下不要求原键流由磁场生成。

## 单个热标的条件

取 $t<T$，$0<\mu(t)<\mu(T)$。令 $l=\lfloor R/100\rfloor$。热态下写
$$
             \mathcal N_l^b(A)=
              E_{Q_{4l},b}^{\rm free}
                    |E[A\mid s_{\partial Q_l}]|,
         \qquad b=\beta_R(s).
$$
最内核只用实际 $b$。设对任意 $\epsilon>0$，全段 $t\le s\le T$ 及充分大 $R$，可选支在 $Q_{\lfloor l/2\rfloor}$ 的两份读数

* $Y_R=p_R^{-1}\sum_{x,i} f_x(E_{x,i}-\bar E_b)$，$E_{x,i}=\cos(\theta_{x+e_i}-\theta_x)$，$f_x\ge0$，$\sum_x f_x=1$，$\bar E_b$ 是全格均值。
* $P_R$ 是实、中性且内部反射不变的普通磁多项式，每阶 $j$ 的每组有序格点系数模至多 $C_\epsilon(R^3 v_R)^{-j}$，有固定阶数上限，可减去其全格均值。阶数及常数只需对本段和给定精度一致。

条件为
$$
                 \boxed{\quad
                        \mathcal N_l^b(Y_R-P_R)\le\epsilon .
                        \quad}                                      \tag{1}
$$
此时有
$$
                            M(t)=\mu(t),
$$
而且这个剂量的热磁聚点分离非零，在可见谱底有原子。只要 (1) 在任意正质量紧段成立，**每个在往后某个有限剂量还会增加的正质量**都有此结论。特别适用真实质量无界的分支。[临界热标的磁投影取等](restore.md)给出一项充分条件。这里测的是能量方向，与[直接磁逼近一枚键流](../mass/pinned.md)的输入不同。

## 两个原格远层读一只小盒

先固定格距，$0<c\le mR\le C$。记 $H_n$ 为整层磁和，$a=\lim e^{mn}H_n$。对任一内部不变且全格均值为零的实局部 $F$，支在 $Q_{l/2}$，有
$$
   \boxed{\qquad
     \limsup_{k,j\to\infty}
         \frac{\sum_{u\in\Pi_{-k},\,v\in\Pi_j}
              |\operatorname{Cov}_b(E_{uv},F)|}
                          {R^2 H_{k+j}}
                   \le C_{c,C}\mathcal N_l^b(F).
          \qquad}                                                   \tag{2}
$$
$E_{uv}$ 是两端点积。可允许 $F$ 为任一有界实读数，格点上界可随 $R$ 增长。

令 $I$ 是 $Q_{4l}$ 的出边，$B=s_{\partial Q_{8l}}$。设 $G$ 是实际全格，$G_I$ 是删 $I$ 后的图。写 $v(B)$ 为 $G_I$ 相对 $G$ 在 $B$ 上的密度。令
$$
                  h(B)=E_G[F\mid B]/v(B).
$$
由[一次内切口](../thermal/collar.md#小端的一阶范数转给一次内切口)，$\|h\|_\infty\le C\mathcal N_l^b(F)$。确实在原图中将 $F$ 投到 $\partial Q_l$，再在 $\partial Q_l$ 与 $B$ 的联合边缘应用固定比例删边上盖。删后独立，第一层边缘即为自由盒所用的边缘。于是对任一外部读数 $U$，
$$
                       E_G[F U]=E_{G_I}[h U],\qquad E_{G_I}h=0 .
$$
只对 $E_{uv}$ 的**余弦**部分作此估计。按[任意给角的中性预报 (2)](../../../ising-to-o-n/work/xy-cft/separated/outer.md#真实外部预测)，$G_I$ 给定 $B$ 后 $E_{uv}$ 相对本图均值的预测一阶范数至多 $2m_u^+m_v^+$。$m_x^+$ 是把 $B$ 全钉在零角时的第一色磁化。此结论对外无穷区域可先截至自由图再穷竭。边界以内已不影响外部，所以 $m_x^+$ 也等于未删图固定同一 $B$ 的磁化。这里只须一阶范数，未声称任意角时对齐磁化的乘积控制两点差的绝对值。

把 $B$ 全对齐换成在其外更大一壳上的固定密度，正如[全对齐的一个固定向量 (5)](../mass/fixed.md#一个固定向量同时控制所有时间)。由标准柱曲率和全格转移隙，
$$
                    \sum_{x\in\Pi_{\pm k}} m_x^+
                          \le C_{c,C} R\sqrt{H_{2k-C_1R}}
$$
对于 $k>C_1R$，$C_1$ 取固定偶整数。分别对两层求和，除以 $R^2 H_{k+j}$，用 $H_n e^{mn}\to a>0$，得 (2)。取极限以前所有交叉和的绝对收敛也由相同估计保证。

## 磁多项式保留原子比例

对 $P_R$ 的单项逐位置应用[两条跨边上盖](../mass/limit.md#不借用粒子极点的谱底)。具体把它展开为中性复角色，实部取余弦。对一组远对及一组近腿，余弦的协方差非负。若远对两枚在实际配对中彼此相接，先抽此组，剩下的磁矩由 Ginibre 至多为未抽时值。这些项由乘积扣掉。余项两端各接一枚近腿，按普通 Wick 估计。故对 $k,j>C_1R$，
$$
       \sum_{u\in\Pi_{-k},\,v\in\Pi_j}
          |\operatorname{Cov}_b(E_{uv},P_R)|
               \le C'_\epsilon v_R^{-2}
                             H_{k-C_1R} H_{j-C_1R} .
$$
两枚近腿各有 $O(R^3)$ 个位置，其余每对在临界磁单位下有固定求和界。除以 $R^2 H_{k+j}$ 再送 $k,j\to\infty$，得到 $C''_\epsilon R a/X_R$。因此在 (1) 成立时，
$$
   \limsup_{k,j\to\infty}
          \frac{\sum_{u\in\Pi_{-k},\,v\in\Pi_j}
                      \operatorname{Cov}_b(E_{uv},Y_R)}
                           {R^2 H_{k+j}}
                \le C_{c,C}\epsilon+C''_\epsilon R a/X_R .           \tag{3}
$$

## 积分穿过一个较高的质量段

由[层导数 (4)](../mass/inversion.md#温度导数的两侧)，对长层距 $n$，$(\log H_n)'$ 是各时间层上放一条各方向能量的协方差和除以 $H_n$。按平移，把每一层的能量和换成 $p_R Y_R$，在**全体层**求和不变。取 $1/n$ 倍，先在逆温上积分，再送 $n\to\infty$，与所引页相同。内部深处用 (3)，两头和外部仍用普通配对。局部移动 $O(R)$ 层不影响固定格距的两端费用。于是几乎处处
$$
                   \mu_R'(s)
                        \le C_{c,C}\epsilon+
                                C''_\epsilon R a_R(s)/X_R ,
                         \qquad a_R(s)=a(\beta_R(s)).                \tag{4}
$$
亦可直接对逐层导数的上极限用 (3) 再作积分，不需要随真实温度可测选择近似多项式。这里用到 $T_R=R^3 p_R$，归一无其它待估系数。

取 $\mu(t)<w<\mu(T)$，积分至 $\mu_R$ 第一次达到 $w$。选 $C_{c,C}\epsilon(T-t)<(w-\mu(t))/4$，于是当 $R$ 足够大，在 $[t,T]$ 中有 $s_R$ 满足
$$
             \mu_R(s_R)\le w,\qquad
             R a_R(s_R)/X_R\ge c_{\epsilon,t,T,w}>0 .
$$
由[较高质量段的尾部下盖 (5)](open.md#只要随后还能跨过一个质量段)，仅用不减性及层原子即可得 $M(t)\le w$。再送 $w\downarrow\mu(t)$，得等号。标准柱上盖给[可见谱底的原子](../mass/fixed.md)，未断言单颗原格原子在目标剂量也保留。
