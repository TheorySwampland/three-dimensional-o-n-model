# 合并角流的条件协方差与负调温响应

**研究推导，待复核。** 有限无自环图，零场铁磁 XY，$0<J_e\le J_{\max}$。以下用两套定向的**差边**，在任意外荷下恢复无源两点的平方衰减。对[只调一个子层的判据](../solid/onset.md#结论)，负响应可全部归到这份协方差平方的损失。最后给出等价的条件平方误差差额。尚未证明所需的损失上界。

## 两套方向

普通有向 Taylor 流的边权为 $(J_e/2)^{n_e^++n_e^-}/(n_e^+!n_e^-!)$。取可行散度 $q$，记配分为 $Z_q$ 且 $c(q)=Z_q/Z_0$。用 $P_{uv}=\mathbf1_u-\mathbf1_v$ 及 $G(u,v)=c(P_{uv})$。每边取一个参考方向，记单表总数为 $N_e$、净数为 $I_e$。独立取散度 $q,r$ 的两表，合并出无向重数 $k_e$，每边副本均匀编号。记合并表为 $M$，其期望记为 $\mathbb E_{q,r}$。写 $n_a(M)$ 为这些有编号副本上散度 $a$ 的定向数。由[两套方向的计数](../solid/global.md#不同位置的矩)，
$$
      \Pr_{q,r}(M)=\frac1{Z_q Z_r}
        \prod_e\frac{(J_e/2)^{k_e}}{k_e!}\ n_{q+r}(M)n_{q-r}(M).
$$
确实，第一套定向保留两表的箭头，第二套只把第二表反向。给定 $M$ 后两套定向独立且分别均匀。

在 $r=0$ 时，以 $\sigma,\xi$ 表这两套同律的定向，在每枚有编号的副本 $a$ 上取值为相对参考方向的正负一。写
$$
     h_a=\mathbb E[\sigma_a\mid M],\quad
     R_{ab}=\mathbb E[\sigma_a\sigma_b\mid M],\quad
     C_{ab}=R_{ab}-h_a h_b .
$$
这些矩阵随 $q,M$ 改变。记 $a\in e$ 表第 $a$ 枚副本来自格边 $e$。任意非负函数 $B(M)$ 和两条端点不交的格边 $e,f$ 满足
$$
 \boxed{\quad
  \mathbb E_{q,0}\left[B(M)
       \sum_{a\in e,\ b\in f}|C_{ab}|\right]
        \le 2\sum_{u\in e,\ v\in f} c(2P_{uv})\,
                        \mathbb E_{q,2P_{uv}}[B(M) k_e k_f].
      \quad}                                                       \tag{1}
$$
右边的 $u,v$ 均指**顶点**，零配分的项按零处理。注意这里的 $c(2P)$ 不乘 $c(q)^{-1}$，或任何按 $q$ 计的长距离损失。

## 在差边上只反转一段

先取一张偶度无向表 $D$，固定两枚端点不交的副本 $a,b$。在均匀无源定向上逐点均匀配对入出半边。给定无向配对后，定向是每个圈独立的公平选择。因此单套方向的 $\mathbb E(\sigma_a\sigma_b)$ 只来自 $a,b$ 在同一圈的部分。此部分的概率至多
$$
                       \sum_{u\in e,\ v\in f}
                               \frac{n_{2P_{uv}}(D)}{n_0(D)}.       \tag{2}
$$
为证，按 $a$ 的尾点 $u$ 及 $b$ 的头点 $v$ 分类，从 $a$ 到 $b$ 含两端沿圈反转。解开在 $u$ 处进入 $a$ 的配对和在 $v$ 处走出 $b$ 的配对，保留其余配对。所得散度为 $2P_{vu}$。若 $u$ 的半度为 $d$，现在有 $d+1$ 枚入腿及 $d-1$ 枚出腿，指定 $a$ 为一枚未配入腿，另一枚未配入腿及剩余双射有 $d(d-1)!=d!$ 种选择，恰和原配对数相同。$v$ 同理。沿未配的 $b$ 开始即可恢复原段，故为单射。最后用全体方向反号得 $n_{2P_{vu}}=n_{2P_{uv}}$。这个操作允许一条圈多次经过相同顶点。

回到两套 $q$ 定向，令 $D$ 为方向相反的全部副本。$D$ 上第一套散度为零，其余共同的方向散度为 $q$。由
$$
            C_{ab}=\tfrac12\mathbb E[
                    (\sigma_a-\xi_a)(\sigma_b-\xi_b)\mid M],
$$
只须看 $a,b\in D$，并付因子二。固定 $D$ 后直接用 (2)，再对所有 $D$ 求和，可以放开 $a,b\in D$ 的限制。因
$$
     \sum_{D\subset M}n_{2P}(D)n_q(M\setminus D)
                     = n_{q+2P}(M)n_{q-2P}(M),
$$
得到逐表的
$$
                 |C_{ab}|\le 2\sum_{u\in e,\ v\in f}
              \frac{n_{q+2P_{uv}}(M)n_{q-2P_{uv}}(M)}{n_q(M)^2}.
$$
上式分子按相反方向的副本集合分组即可。乘回合并表的权，逐个有编号副本相加便是 (1)。

## 有界源下的稀疏行

若 $\sum_i(q_i)_+\le k_*$ 有固定上界，右侧任一 $\mathbb E_{q,2P} k_e k_f$ 有与位置和体积无关的上界。这里可用[固定散度的单边计数](../response/gatecount.md#固定散度的普通箭头)。直接地，给定单表无向重数后，其净数 $I_e$ 的条件方差不超过 $N_e$，条件均值模不超过源的总正量。在此单表中删去一对反向箭得
$$
                  \mathbb E N_e^2=\mathbb E I_e^2+J_e^2 .
$$
故二次矩有固定上界。由[荷方向对数凹](../xy/interval.md#同一个整数表的所有倍数)还有 $c(2P)\le c(P)^2$。结合 (1) 得
$$
 \boxed{\quad
     \mathbb E_{q,0}\sum_{a\in e,\ b\in f}|C_{ab}|
                \le C_{k_*,J_{\max}}\sum_{u\in e,\ v\in f}G(u,v)^2.
      \quad}                                                       \tag{3}
$$
特别在[稀疏的两组穿面键](../solid/onset.md#结论)的并集 $E$ 上，任一 $e\in E$ 的非对角行绝对和的期望都是 $o(1)$，对所有有界源一致。这里是先对**给定**行取期望。原列的温度和位置稀疏性正好可用于 $G^2$，只用 Cauchy 先取平方再估会损失一次幂。

另有一个不取绝对值的精确式。对任意格边实表 $w$，
$$
             \mathbb E_{q,0}\sum_{a,b} w_{e(a)}w_{e(b)} C_{ab}
                       = 2\mathbb E_{0}\left(\sum_e w_e I_e\right)^2
                       \le 2\sum_e J_e w_e^2.                       \tag{4}
$$
等号仍用两套方向作差，它们的差恰是第二份物理流的两倍。末式由无源角积分加入实相位 $s w$，对净流的特征函数在零取二阶导数。所得净流方差是 $\sum J_e w_e^2\langle\cos\nabla_e\theta\rangle$ 减去 $\sum_e J_e w_e\sin\nabla_e\theta$ 的方差。

## 负二阶项的全部来源

令 $\mathcal D_w=\sum_e w_e J_e\partial_{J_e}$，用两次此算子时 $w$ 固定。写 $W$ 为副本上的对角矩阵，第 $a$ 个值是 $w_{e(a)}$。则
$$
 \boxed{\begin{aligned}
          \frac{\mathcal D_w c(q)}{c(q)}
                    &=\mathbb E_{q,0} h^{\mathsf T}W h,\\
          \frac{\mathcal D_w^2 c(q)}{c(q)}
                    &=\mathbb E_{q,0}\operatorname{tr}(WRWR)
                       -\mathbb E_{0,0}\operatorname{tr}(WCWC)\\
                    &=\mathbb E_{q,0}\operatorname{tr}(WCWC)
                       -\mathbb E_{0,0}\operatorname{tr}(WCWC)\\
                    &\quad+2\mathbb E_{q,0}h^{\mathsf T}WCWh
                          +\mathbb E_{q,0}(h^{\mathsf T}Wh)^2 .
 \end{aligned}}                                                     \tag{5}
$$
事实上 $\mathcal D_w\log c$ 是两份物理计数 $N(w)=\sum_e w_e N_e$ 的均值差。在合并表上两计数之差为 $\sum_a w_{e(a)}\sigma_a\xi_a$。条件一、二次矩分别为 $h^{\mathsf T}Wh$ 和 $\operatorname{tr}(WRWR)$。又
$$
         \frac{\mathcal D_w^2 c}{c}
            =\operatorname{Var}_q N(w)-\operatorname{Var}_0 N(w)
                  +(\mathbb E_q N(w)-\mathbb E_0 N(w))^2 .
$$
在两表独立时把两份方差和写成计数差的二次矩减去均值差平方。用两份无源表时 $h=0$，故得到 (5) 的第二行。展开 $R=C+hh^{\mathsf T}$ 给余式。两项显含 $h$ 的量都非负，$w$ 有任意符号也一样。

当 $w=\mathbf1_A$ 时，将两份物理流中的第二份单独保留，写 $Y_a$ 为其第 $a$ 枚带编号的净方向，在第一份所占的副本上置零。于是 $Y_a=(\sigma_a-\xi_a)/2$。有
$$
      \mathbb E[YY^{\mathsf T}\mid M]=C/2.
$$
令 $Y_A$ 限于 $A$ 的副本，记 $\mathcal E_q(A)$ 为在合并表 $M$ 下预测 $Y_A Y_A^{\mathsf T}$ 的期望最小平方误差，按矩阵元逐项求和。全体平方和恰为第二份物理流在 $A$ 的总数平方，其期望与 $q$ 无关。因而
$$
         \mathbb E_{0,0}\operatorname{tr}(WCWC)
              -\mathbb E_{q,0}\operatorname{tr}(WCWC)
                         =4[\mathcal E_q(A)-\mathcal E_0(A)].         \tag{6}
$$
这里的被预测者始终来自一份无源物理流，另一份提供叠加的未知计数。

取[单个子层调温 (1)](../solid/onset.md#结论)中的 $A=D$、$q=x-y$ 及 $w=\mathbf1_D$。因为 $J_e=s$ 在 $D$ 上相同且有固定正下界，$\mathcal D_w=s D_D$，$\mathcal D_w^2=s^2D_D^2+s D_D$。故若存在所假设的开温带，沿该构造必有
$$
      \frac{\mathcal E_q(D)-\mathcal E_0(D)}
                 {(\log R)\ \mathbb E_{q,0}\sum_{a\in D}h_a^2}
                      \longrightarrow+\infty .                     \tag{7}
$$
上式使用整个子层，未把原判据的两组稀疏键横向混合项逐项作符号替换。式 (3) 的行界本身未导出 (7) 的反向不等式。所需的上界必须按实际的小响应 $\mathbb E_{q,0}\sum h_a^2$ 缩放。
