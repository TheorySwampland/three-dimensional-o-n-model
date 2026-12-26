# 正场中两个任意端的窗乘积与实际驻留

**研究推导，待复核。** 把[折叠后的横向四点](../arm/axis.md#四点估计)放进[切口的交替取色](bridge.md#多次切口的交替取色)。这样可去掉[两端乘积下界 (3)](point.md#通过一枚窗连接两端)的正场比例损失，同时得到双流桥真正实现在该窗驻留的条件。

## 保留两条长腿

在[有限图自环](point.md#有限图自环)的记号下，改用
$$
        B_*(i,j)=K(i,j)+m_i m_j,\qquad
        V_*=\sum_{ij}w_i w_j B_*(i,j)^2,\qquad
        R_*=\sum_{ij}w_iw_j K(y,i)B_*(i,j)K(x,j).
$$
$T_i$ 为[双流横向桥](bridge.md#定义)的[自环局部时间](../../sector/local.md#可调的自环)，即逐点自环耦合 $t$ 时所用自环数除以 $t$ 的极限，记 $T_w=\sum_i w_i T_i$。带振幅 $p_i$ 时应在该局部时间的单纯形份额外乘 $2p_i^2$，因为两份自环的合计数此时是均值 $2t p_i^2$ 的 Poisson 变量。普通场边的端头不参与幽灵点的配对，对普通点上的单纯形插入没有影响。于是
$$
 \boxed{\begin{aligned}
   \mu_{xy}(T_w)&\ge 2[U_{xy}-H K(x,y)],\\
   \mu_{xy}(T_w^2)&\le C [K(x,y)V_*+R_*],\\
     (U_{xy}-H K(x,y))_+^2&\le C K(x,y)[K(x,y)V_*+R_*].
 \end{aligned}}                                                       \tag{1}
$$
这里 $U_{xy}=\sum_i w_i K(x,i)K(y,i)$，$H=\sum_i w_i m_i^2$，常数为数值常数。$x,y$ 可为非负权。

第一行照一次切口，最后一行用 Cauchy。第二行说明二次切口中的改动。取两条自环各一半及两个原端作 $\mathcal Y$ 标签，剩余的两枚 $\mathcal X$ 标签分别在 $i,j$。在从两份物理矩中分离横纵色后，若两枚 $\mathcal X$ 同份，则由
$$
        \langle X_i X_j\rangle\le K(i,j)+m_i m_j
$$
控制，分属两份则恰为 $m_i m_j$。若横向标签分成两对，各按真实 $K$ 计。若四枚同份，按[折叠四点上界](../arm/axis.md#四点估计)，
$$
 \langle Y_xY_yY_iY_j\rangle
 \le K(x,i)K(y,j)+K(x,j)K(y,i)+4 K(x,y)B_*(i,j).
$$
因此对 $i,j$ 的两次切口至多为常数乘
$$
       B_*(i,j)[\,K(x,i)K(y,j)+K(x,j)K(y,i)+K(x,y)B_*(i,j)\,].
$$
乘 $w_iw_j$ 求和即得。可逐点加耦合 $t w_i$ 的自环而只放大总次数。给定原表及单纯形份额时，自环在各段中由 Poisson 分拆独立计数，故这和先用共同耦合 $t$ 再取 $T_w$ 的极限相同。

## 任意两外端

采用[三维弱窗条件及裁剪窗](point.md#三维窗)，记 $f$ 为 $Q'$ 的均匀概率。对任意非负权 $x,y$ 有
$$
      \boxed{\qquad K(x,y)\ge c\, K(x,f)K(f,y)/a_s^2 .\qquad}          \tag{2}
$$
这是[零场乘积下界](../arm/relay.md)在弱窗正场中的版本。端点处的纵磁化可以比横向响应大任意倍。

具体地，不妨 $A=K(x,f)$、$D=K(y,f)$ 均非零。将 $f$ 限制到同时满足 $K(x,i)\le4A$、$K(y,i)\le4D$ 的点，得到总质量至少一半的 $w$。在其支撑上由[单点下界](point.md#三维窗)又有 $K(x,i)\ge cA$，$K(y,i)\ge cD$。故
$$
  U_{xy}\ge c' AD,\qquad H\le\epsilon^2 a_s^2,\qquad
  V_*\le C a_s^4,\qquad R_*\le C AD a_s^2 .
$$
最后两项用 $B_*(i,j)$ 的窗内二次均值界。代入 (1) 立得 (2)。

## 驻留判据

设 $K(x,y)>0$。记 $\mathbb P_{xy}$ 为桥测度除以此数，定义
$$
     d(x,y;f)=\frac{K(x,f)K(f,y)}{a_s^2 K(x,y)}.
$$
(2) 给 $d\le C$。对任一事先固定的 $d_0>0$，只要弱场条件中的 $\epsilon$ 再依 $d_0$ 缩小，便有
$$
       d\ge d_0\quad\Longrightarrow\quad
       \mathbb P_{xy}\left\{\sum_{i\in Q}T_i\ge c_{d_0}s^3a_s^2\right\}
                                                   \ge c_{d_0}.       \tag{3}
$$
事实上按上一节的 $w$，(1) 给出 $\mathbb E_{xy} T_w\ge c_{d_0} a_s^2$，$\mathbb E_{xy}T_w^2\le C a_s^4$。Paley–Zygmund 及 $w_i\le C/s^3$ 证明 (3)。因 $0\le T_i\le 2p_i^2$，实际访问的不同点数也有同阶下界。特别对 $x=f$，第一腿 $K(f,f)\ge c a_s^2$，不约束 $y$ 即可取固定 $d_0$。

反过来，对 $E\subset Q'$、$\rho=f(E)$ 和任一 $2\Delta<\alpha<3/2$，有
$$
    \boxed{\quad
     \mathbb E_{xy}\left[\left(\sum_{i\in E}T_i\right)^2\right]
      \le C_\alpha(s^3a_s^2)^2
                      [\,\rho^{2-2\alpha/3}+d(x,y;f)\rho^{2-\alpha}\,].
    \quad}                                                           \tag{4}
$$
取 $w=f|_E$。此时 $V_*\le C a_s^4\rho^{2-2\alpha/3}$，而 $B_*$ 在 $E$ 上以 $w$ 加权的算子范数由最大行和界为 $C a_s^2\rho^{1-\alpha/3}$。用[相对响应二阶界 (5)](row.md#三维弱窗上的上尾)控制 $K(x,\cdot),K(y,\cdot)$ 的 $L^2(w)$ 范数，得到 $R_*\le C AD a_s^2\rho^{2-\alpha}$。代入 (1) 即得 (4)。这也覆盖 $d=0$ 的情形，此时 $R_*=0$。

若两端被一组中间窗隔开，上述结论仍未证明其中某窗的 $d$ 有固定下界。尤其不能从桥一定访问某窗推出它按 (3) 的量级驻留。
