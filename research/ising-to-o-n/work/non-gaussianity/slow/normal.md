# 普通窗的一访迫使真空圈有三次时间

**有限图推导，待复核。** 在任意有限零场铁磁 XY 图工作，允许实际平方半径 $a_i>0$ 不等。$z_i=\sqrt{a_i}e^{\mathrm i\theta_i}$，$X_i=\sqrt2\Re z_i$，$Y_i=\sqrt2\Im z_i$。记 $V_a(f,f)=\langle X_f^2\rangle_a$，实际时间普通桥 $\mu^a_{f,f}$ 的总质量即为 $V_a(f,f)$。下文对所有缩小的半径表 $q\le a$ 使用同样的规范。在每张图中，所有角变量和物理读数均带当前表的半径。

## 结论

给定任意 $v_i\ge0$，令
$$
 \begin{aligned}
    C&=\sum_i v_i \Re z_i^2,\qquad w=vT^\gamma=\sum_i v_i T_i^\gamma,\\
    D(q)&=\langle C^2\rangle_q
        =\tfrac12\sum_{i,j}v_i v_j\langle z_i^2\bar z_j^2\rangle_q,\\
    B(q)&=\int w\,d\mu^q_{f,f},\qquad
    R(q)=\sum_i v_i\int w^2\,d\mu^q_{ii}.
 \end{aligned}
$$
对任意 $K,b>0$，存在 $c(K,b)>0$，使对任意非负窗 $f$ 有
$$
       \boxed{\qquad
               V_a(f,f)=1,\quad D(a)\le K,\quad B(a)\ge b
                        \quad\Longrightarrow\quad R(a)\ge c(K,b).
          \qquad}                                                 \tag{1}
$$
不假定 W、平移不变性或任何磁四阶亏损很小。取 $v=\mathbf1_S/m$ 时，$R=2M_3/m^3$ 是[同圈的三次时间 (5)](circuit.md#计算同圈的费用)。在 $K(S,S)\lesssim m^2$ 时，只要一枚归一磁窗的平均占时 $\gtrsim m$，就有 $M_3\gtrsim m^3$。特别，若还有 $\operatorname{Tr}G_S^2\lesssim m^2$，则[本征值下界 (4)](circuit.md#计算同圈的费用)给出一枚对所有弱端都有效的本征窗。这里不用单独估计跨块根闭迹的硬命中。

## 根闭迹的两个算子

对半径表的函数 $h$ 写
$$
 \begin{aligned}
      (Lh)(q)&=\sum_i v_i\int w h(q-T^\gamma)\,d\mu_{ii}^q,\\
      (\mathcal Ah)(q)&=\sum_i v_i\int
                  \left[h(q)-h(q-T^\gamma)\right]\,d\mu_{ii}^q .
 \end{aligned}
$$
$L$ 是正核，$\mathcal A$ 是根闭迹削弱过程的负生成元。确实在 XY 图，$\mu_{ii}^q$ 质量是 $q_i$，故没有额外系数。由[一访切口及时间衰减 (5)–(6)](../traceaxis/active.md#普通链的绝对时间)，
$$
          L1=D,\qquad \mathcal A D=R,\qquad
                         \mathcal A V(f,f)=B.                     \tag{2}
$$
第二式中 $D$ 直接用一条 $i\to i$ 桥带权 $v_i w$ 表示，沿新根闭迹削弱多乘一次 $w$。等价地交换两条整桥的次序，根在扣过另一条桥以后的剩余质量由 $q_i$ 改成 $q_i-T_i$。固定有限图上所有 $w$ 都受 $\sum_i v_i a_i$ 上控。

角度 Ginibre 及显式的振幅因子给 $D(q')\le D(q)$、$V_{q'}(f,f)\le V_q(f,f)$ 于 $q'\le q$，见[条件角度比较](../../os/vector/cluster.md#振幅单调差与正链权)。特别
$$
      0\le D(q)^2-(LD)(q)\le (1+K)R(q),\qquad
                       (LR)(q)\le D(q)R(q).                       \tag{3}
$$
首式在 $w\le1$ 时直接用 $\mathcal A D=R$，$w>1$ 时把差换成 $K$，把 $w$ 放大为 $w^2$。第二式把 $L$ 用的一条桥移到 $R$ 用的那条桥以后，只需在其余图上用 $D(q-T^\gamma)\le D(q)$。这里没有要求 $R$ 逐图单调。

## 三次时间很小时的特征函数

记 $\phi_q(t)=\langle e^{\mathrm i t C}\rangle_q$。对每个固定的 $T_0<\infty$，有
$$
       \boxed{\quad
          \sup_{|t|\le T_0}
               |\phi_q(t)-e^{-t^2 D(q)/2}|\le C(K,T_0) R(q)
                                       \qquad(q\le a).
        \quad}                                                    \tag{4}
$$
事实上按[共同染色 (2)](../traceaxis/color.md#一份公共的底层测度)，$X_i^2$ 或 $Y_i^2$ 的插入给一条 $i\to i$ 普通桥，$C$ 是余图读数加上 $w$ 或减去 $w$。用 $\Re z_i^2=(X_i^2-Y_i^2)/2$ 得
$$
          \phi'_q(t)
             =-\sum_i v_i\int \sin(tw)\,\phi_{q-T^\gamma}(t)
                                                    \,d\mu_{ii}^q .
$$
故 $\phi'_q(t)=-t(L\phi_\cdot(t))(q)+O(t^2R(q))$，只需 $|\sin x-x|\lesssim x^2$。对 $g_q(t)=e^{-t^2 D(q)/2}$，由 (3) 及实指数的差分，
$$
        |g'_q(t)+t(Lg_\cdot(t))(q)|
              \le |t|^3\big[D(q)^2-(LD)(q)\big]/2 .
$$
从零开始积分，对 $e_q(t)=|\phi_q(t)-g_q(t)|$，$0\le t\le T_0$，得到
$$
         e_q(t)\le C(K,T_0)R(q)+\int_0^t s(Le_\cdot(s))(q)\,ds.
$$
用 $LR\le K R$ 迭代，常数项的费用至多乘 $e^{K T_0^2/2}$。剩项在 $l$ 次迭代后至多 $2(KT_0^2/2)^l/l!$，因 $L1\le K$。取极限并用共轭对称即得 (4)。

## 同时在普通桥的余图上读数

简记 $V(q)=V_q(f,f)$、$V(a)=1$。先读一条 $f\to f$ 桥，令 $q_*=a-T^\gamma$。则
$$
  \boxed{\quad
       \int R(q_*)\,d\mu_{f,f}^a\le R(a),\qquad
       0\le\int [D(a)-D(q_*)]\,d\mu_{f,f}^a
                              \le\sqrt{R(a)B(a)} .
       \quad}                                                     \tag{5}
$$
第一式先读 $R$ 中的根闭迹，随后余图的 $V$ 至多为一。第二式也交换两桥，居中的积分等于
$$
           D(a)V(a)-(LV)(a)=\sum_i v_i\int
               w\left[V(a)-V(a-T^\sigma)\right]\,d\mu^a_{ii}(\sigma).
$$
差在 $[0,1]$ 中，故用 Cauchy 及 $\mathcal A V=B$ 即得。于是
$$
     \left|\langle X_f^2 e^{\mathrm i t C}\rangle_a
                       - e^{-t^2 D(a)/2}\int e^{\mathrm i t w}\,d\mu^a_{f,f}\right|
            \le C(K,t) R(a)+\tfrac12 t^2\sqrt{R(a)B(a)} .          \tag{6}
$$
确实用第一轴染色，$\langle X_f^2 e^{\mathrm i t C}\rangle_a$ 正是
$\int e^{\mathrm i t w}\phi_{q_*}(t)d\mu^a_{f,f}$，再应用 (4)–(5)。

## 高斯测度不能承受这样的正位移

反设沿一列图 (1) 的三个条件均成立而 $R(a)\to0$。由一访的物理公式 $B(a)=\langle C X_f^2\rangle_a$ 和磁四阶界，$b\le B(a)\le\sqrt{3D(a)}$。可取子列 $D(a)\to D_0>0$。由 (4)，$C$ 收敛到 $N(0,D_0)$。

在概率桥 $\mu^a_{f,f}$ 上，$w$ 一致可积。具体地，取 $\psi_l(x)=\operatorname{sgn}(x)(|x|-l)_+$。按[实际时间尾 (4)](../replica/orthogonal.md#混合桥的时间不会丢到大值)，
$$
           \int (w-l)_+\,d\mu^a_{f,f}
             \le \langle X_f^2\psi_l(C)\rangle_a
             \le C_K l^{-1/2}.
$$
第一步亦可在每条桥后读余图上均值为零的 $C_*$，用 $\psi_l(w+C_*)\ge w+C_*-l$ 及对称性。第二步只要 $C$ 的二阶矩及 $X_f$ 的八阶矩。故可再取子列使 $w$ 收敛到某非负变量 $W$，且 $\mathbb E W\ge b$。

在原图取 $(C,X_f)$ 的共同弱极限，记为 $(Z,X)$。磁矩上界给一致可积性，故由 (6) 和特征函数唯一性，权 $X^2$ 下的 $Z$ 恰为 $N(0,D_0)$ 与 $W$ 的卷积。于是
$$
                 \mathbb E[X^2\mid Z=z]
                     =\mathbb E\exp\left(\frac{zW-W^2/2}{D_0}\right)
                   \quad\text{于几乎所有 }z .
$$
取 $0<r<s<\infty$ 使 $p=\Pr(r\le W\le s)>0$。在 $z>0$ 右边至少为 $p\exp((rz-s^2/2)/D_0)$。因此对任意 $h>0$，
$$
          \mathbb E e^{hX^2}\ge
               \mathbb E\exp\big(h\,\mathbb E[X^2\mid Z]\big)
                                       =\infty .
$$
而[单色高斯矩界](../amplitude/tilt.md#一根外腿的高阶相对估计)给 $0<h<1/2$ 时 $\mathbb E e^{h X^2}\le(1-2h)^{-1/2}$。矛盾，证明 (1)。

在同一张图的不同检测区可分别用这个结论。它不把磁窗本身认成高斯，也没有要求时间的极限有密度。分量限制来自 (3)、(5) 中当半径减小时的确定性单调性。
