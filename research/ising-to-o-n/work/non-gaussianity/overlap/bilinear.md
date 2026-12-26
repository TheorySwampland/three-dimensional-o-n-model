# 后段占用与当前另开桥的有号二次型

**研究推导，待复核。** [一侧二次荷源](heat.md)的上界对有号终端测试仍是二次型不等式。它还给出在当前图上另开任意固定条桥、每条至多标一次的同窗公式。允许在真入步、停留中途或任何其它实际前缀使用，不要求未动开侧。

## 终窗与时钟

沿用[一访的假设和单位](heat.md#结论)，主桥终窗 $f$。给有限张非负光滑紧支窗表 $g_j$，各 $g_j\le f$，包括 $f$ 自己。取任一实线性组合 $g$，置
$$
 \begin{aligned}
       l(g)&=V_q(y,g)/V_q(y,f),\\
       m_v(g)&=\mathbb E_\sigma[L_{\sigma,\tau}(v)g_I/f_I],\\
       B_v(g,h)&=\int L(v)\,d\mu^q_{g,h},\\
       C_v(g,h)&=\alpha\int v\,p_g p_h,\qquad
                     A_v=B_v-C_v .
 \end{aligned}
$$
其中 $I$ 是原桥实际终端，$v$ 为固定光滑非负紧支时钟，$p_g=G*g$，$d=d_\sigma$ 沿用所引记号。于是对每个实 $g$，
$$
 \boxed{\qquad
       A_v(g,g)\le 2d\, l(g)m_v(g)+o_{\mathbb P}(1).
        \qquad}                                                      \tag{1}
$$
误差对全部未完成前缀及有界系数表一致。所以在任何联合聚点，
$$
     \mathcal D_v=d(l\otimes m_v+m_v\otimes l)-A_v\succeq0
$$
在有号终窗上成立，$A_v(g,g)\ge0$ 则只对非负窗保证。特别地，对正窗 $g,h$，
$$
   d\big(\sqrt{l(g)m_v(h)}-\sqrt{l(h)m_v(g)}\big)^2
        \le A_v(g,h)
        \le d\big(\sqrt{l(g)m_v(h)}+\sqrt{l(h)m_v(g)}\big)^2.        \tag{2}
$$
这是对 $\mathcal D_v$ 用 Cauchy。所以 $A_v$ 在两根非负腿上逐项非负。所有同号的额外一访在 $d=0$ 时一起消失。

## 两枚独立荷源

分别取正负磁源为 $z_a,\bar z_b$，$a,b$ 为该窗表中的组合，按复双线性延展。对固定 $\gamma\ge0$，
$$
 \begin{aligned}
      E&=\exp\{z_a+\bar z_b+\gamma D\},\qquad
        D=\frac1{m_R}\sum_i v(i/R)z_i^2,\qquad
        H=G(a,b)+\gamma C_v(b,b).
 \end{aligned}
$$
当前图上有
$$
 \boxed{\begin{aligned}
       \langle E\rangle_q
            &\simeq e^H\big(1+d\,l(a)l(b)+\gamma A_v(b,b)\big),\\
       \langle z_y E\rangle_q/V_q(y,f)
            &\simeq e^H l(b),\\
       \langle \bar z_y E\rangle_q/V_q(y,f)
            &\simeq e^H\big(l(a)+2\gamma m_v(b)\big).
 \end{aligned}}                                                     \tag{3}
$$
这里及下文 $\simeq$ 表示依概率在所有前缀上、任一固定复紧集上一致逼近，$\gamma$ 也可取紧集内的复数，钟也可用有限多枚非负钟的复线性组合。

第二、三式先逐系数用[活动腿 (2)](heat.md#有限图的两种活动腿)。第一种根接原终点时多乘 $b_I/f_I$。第二种直接接磁端乘 $a_I/f_I$，经过时钟则乘 $2\gamma L_{\sigma,\tau}(v)b_I/f_I$。其它腿在末图上直接用[末图系数 (6)](heat.md#从末图传回的两份系数)，其证明允许那些腿分别使用 $a,b$，因为磁腿只将 $f,f$ 追加桥改为 $a,b$ 或 $b,b$。所有换窗比都有界，一阶绝对误差可先乘全程绝对时间再用极大不等式。

为证第一式，先取非负系数且 $b\ge c f,\ c>0$。考虑 $ta,tb$，以 $s=t^2$ 按[交错 (4)](heat.md#保留稳定性与两种符号)去掉 $\langle E\rangle_q$ 的一根。所需单腿为第二式除以 $t\,l(b)$，分母中的 $l(b)\ge c$，常数项为一。故除掉一根后给 $e^{sH}$，这一根的参数就是
$$
  V_q(a,b)-G(a,b)+\gamma A_v(b,b)+o_{\mathbb P}(1)
       = d\,l(a)l(b)+\gamma A_v(b,b)+o_{\mathbb P}(1).
$$
末步用[任意前缀的秩一方向](../spur/direction.md#结论)，恢复原始单位。参数一致紧，因为两项的未减量由常数倍的 $V_q(f,f)$ 和 $B_v(f,f)$ 控制，后一项已由[一访上界](heat.md#结论)一致有界于概率意义。对三式的复紧集上界，在磁源和二次源都用正包络即可。两份活动腿用所引证明末段的交错，再以第一式及 $m_v(f)$ 的紧性控制。因此可用正规族或逐阶极化推广。若只先要求可数稠密的正参数，取任一违例子列，逐步要求有限张表上的小误差，抽出所有紧量收敛的确定性违例列，再用解析唯一性即得矛盾。非负窗 $g$ 若由含负系数的组合给出，也可把它除以固定常数直接添为另一列。

现在取 $a=f$，$b=\epsilon f+\mathrm i t g$，$\epsilon>0$。在[反号活动腿 (5)](heat.md#保留稳定性与两种符号)中，负腿各实际坐标仍有非负实部，即使 $g$ 有号。取 $\gamma=1$，代入 (3) 后在共同聚点消去指数模平方，令 $\epsilon\downarrow0$，有
$$
             1+t^2\{2d\,l(g)m_v(g)-A_v(g,g)\}\ge0 .
$$
由任意实 $t$ 得 (1)。另一方面，对非负 $g$ 由第一式先取 $a=0,b=g+c f$，读根参数非负，再令 $c\downarrow0$，得 $A_v(g,g)\ge0$。

## 在当前图追加任意固定条数

取 $j$ 条 $a\to b$ 的新桥不带标记，另取 $k$ 条 $b\to b$ 的新桥各读一枚钟 $v_1,\ldots,v_k$。从当前图 $q$ 开始，共用一份扣量表，未归一积分记为 $I_{j,k}$，被积函数为末 $k$ 条桥对应时间的乘积。设
$$
    G_0=G(a,b),\qquad C_i=C_{v_i}(b,b),\qquad A_i=A_{v_i}(b,b).
$$
则
$$
 \boxed{\begin{aligned}
   I_{j,k}\simeq{}&
        G_0^j\prod_{i=1}^k C_i
         +j d\,l(a)l(b)G_0^{j-1}\prod_{i=1}^k C_i
              +G_0^j\sum_{i=1}^k A_i\prod_{s\ne i} C_s .
 \end{aligned}}                                                     \tag{4}
$$
$j=0$ 时省去中项。事实上将正磁源乘 $\lambda$，二次源换为 $\sum_i t_i D(v_i)$。取 $\lambda^j\prod_i t_i$ 系数乘 $j!$，每枚二次源各自与两枚负磁腿相配，正好读一条 $b\to b$ 桥的一次时间。用 (3) 即得。各不带标记桥的起窗还可分别极化，负端 $b$ 也允许对所有负腿作共同极化。没有把不同终点任意指定到不同的带标记桥。

以 $a=b=f$ 为例，令 $g_0=G(f,f)>0$，追加 $n$ 条不带标记的 $f\to f$ 桥，以它们在当前图上共表的总质量归一。在此测度下取任意不同的 $k\le n$ 个编号，各读一次时间。其条件期望为
$$
   \prod_i \frac{C_i}{g_0}
        +\frac1{g_0+n d}\sum_{i=1}^k
              \left(A_i-\frac{d C_i}{g_0}\right)
                            \prod_{s\ne i}\frac{C_s}{g_0}
        +o_{\mathbb P}(1).
$$
这仅将非负的未归一修正分到全部编号，先固定 $n$ 取极限。$d=0$ 的聚点上修正消失。$d>0$ 的聚点上也至多在一条桥上取一个额外时间读数，没有两项 $A_i$ 同时出现。
