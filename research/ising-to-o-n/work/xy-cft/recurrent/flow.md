# 给两条开迹同时加质量时四点亏损的微分

**有限图推导，待复核。** 用[任意背景的有向核](reciprocity.md)，$p_i>0$、$P$ 为任一中性整数荷。仍取红加蓝为 $\alpha$，红减蓝为 $\eta$。记 $\mathcal L_x$ 为[根闭迹删除](../separated/erasure.md#删圈与改变初始荷)中只有 $x$ 取单位系数的生成元。删去一条根闭迹前后的有向核之差为 $D=K-K'$。

## 一阶式

令
$$
    \Gamma_x(ab;cd)=
      \int (D_{ac}D_{bd}+D_{ad}D_{bc})\,d\mu^P_{xx}.
$$
对任意有标签四端，有
$$
 \boxed{\begin{aligned}
     -2\mathcal L_x W_{ab;cd}
       ={}&K_{ax} W_{bx;cd}+K_{bx} W_{ax;cd} \\
          &+K_{xc} W_{ab;xd}+K_{xd} W_{ab;xc}
                  -4\Gamma_x(ab;cd).
 \end{aligned}}                                                      \tag{1}
$$
四端重合和有号测试都允许。逐项右侧作为整体非负的结论只用于四枚测试均非负时。特别任意非负窗 $f,g$ 都有
$$
  \boxed{\quad
    0\le -\mathcal L_x W_{ff;gg}
      = K_{fx} W_{fx;gg}+K_{xg} W_{ff;xg}
                 -4\int D_{fg}^2\,d\mu^P_{xx}.
      \quad}                                                       \tag{2}
$$
式 (1) 前四项是四根外腿的各一次插入。末项是**同一处**开出的根闭迹，按两枚核的实际增量取积。由 (2) 只能直接得到平方项与一次插入同阶的上界。

## 三对标签的分组

对四阶量 $F=H_{ab;cd}$ 及 $W=W_{ab;cd}$，记 $m_F=-\mathcal L_x F$、$m_W=-\mathcal L_x W$。由[共同的时间衰减](../separated/erasure.md#同一个缺损的生存律)，$m_F$ 正是物理源 $P+a+b-c-d,-P$ 的两条 $\alpha$ 开迹在 $x$ 的时间之和的积分，$m_W$ 是物理源 $P+a-c,-P-b+d$ 中指定 $a\to b,d\to c$ 的两条开迹在 $x$ 的总时间积分的两倍。后者的系数二由[有向行均值](../separated/terminal.md#精确均值和平方)的搭档交换，或把第二条整迹反向而交换 $c,d$ 的角色得到。

在 $x$ 放一枚正、一枚负标签，记为 $x_+,x_-$。一条开迹上的标记时间，就由各自另接一条标号腿至这两枚标签来计。因为原来 $x$ 有 $r$ 次配对时，选定一处插入使分母多出 $r+1$，连同 $p_x^2$ 正好是该处时间的条件均值。插入后 $\eta$ 总荷为 $2P+a+b-c-d$，加了 $p_x^2$，归一化始终为 $Z_p(P)^2$。固定这个 $\eta$ 方向要求，$\alpha$ 可按任一给定的端点配对沿路反向，只需各对外腿一正一负。反向不改边权及局部配对分母。

用 $m_a,m_b$ 表 $m_F$ 中标记落在分别从 $a,b$ 出发的开迹上的质量，以 $m_c,m_d$ 表落在分别以 $c,d$ 终止的开迹上的质量。则
$$
           m_a+m_b=m_c+m_d=m_F .
$$
用 $s$ 表 $m_W/2$ 中标记落在 $a\to b$ 上的质量，$t$ 表它落在 $d\to c$ 上的质量。所以 $m_W=2(s+t)$。

在乘积 $K_{ax}H_{bx;cd}$ 中，取物理源 $P+b+x-c-d,-P-a+x$，故 $\alpha$ 三个正端为 $b,x,x$，负端为 $a,c,d$。若 $a$ 接到某个 $x$，选定这个 $x$ 以后把相应段反向，就恢复原来从 $a$ 出发的开迹上的标记。两种选择共给 $2m_a$。若 $a$ 接 $b$，另外两个 $x$ 各接 $c,d$ 中之一，固定标号后按段反向即为 $d\to c$ 上的标记，故共给 $2t$。同样有
$$
 \begin{array}{ll}
       K_{ax}H_{bx;cd}=2m_a+2t,& K_{bx}H_{ax;cd}=2m_b+2t,\\
       K_{xc}H_{ab;xd}=2m_c+2s,& K_{xd}H_{ab;xc}=2m_d+2s .
 \end{array}                                                        \tag{3}
$$
所有位置相同的情形仍按标号段反转。以 $\mathcal I$ 表 (1) 中对四腿的插入和，不含 $\Gamma$。因此
$$
               \mathcal I H=4m_F+2m_W .
$$
若 $B=K_{ac}K_{bd}+K_{ad}K_{bc}$，由[二点漂移](../separated/erasure.md#有向二点核的微分) $-\mathcal L_x K_{ab}=K_{ax}K_{xb}/2$ 及跳跃的乘积公式，
$$
             -\mathcal L_x B=\tfrac14 \mathcal I B-\Gamma_x .
$$
最后 $B=F+W$，相减得到 (1)。

## 原始开迹的时间预算

初始 $p=1,P=0$，四枚外端都按同一非负窗 $f$ 求和。取上述 $m_W/2$ 对应的两条开迹的概率律，即按[同号相连](../../large-charge/jointgate.md#同号相连和单点标记)取条件，假设 $W_{ff;ff}>0$。以 $T_x^{(1)}+T_x^{(2)}$ 计两条开迹在 $x$ 上所用的实际时间。若正数表 $v$ 满足
$$
                 v_x G_{xf}\le A f_x\qquad(\text{所有 }x),
$$
则由 (2) 与 $\sum_x f_x W_{xf;ff}=W_{ff;ff}$ 得
$$
      \mathbb E\sum_x v_x(T_x^{(1)}+T_x^{(2)})\le 2 A .
$$
这里允许 $v_x=0$。例如取有限格点盒上常值窗，$v$ 取该盒指示除以二点最大行和时可取 $A=1$，无需四点亏损的任何一致下界。故在这两条开迹上同时加上述实际时间的固定 $t\ge0$ 倍作为杀死势，存活质量至少是原质量的 $e^{-2t}$ 倍，由 Jensen 得出。此预算本身没有把杀死后的四点恢复成只在四腿上加确定预解式的结果。
