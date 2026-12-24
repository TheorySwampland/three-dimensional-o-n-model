# 近窗供给的两种颜色共用一枚磁团簇

**研究推导，待复核。** 采用[交点处的磁质量](joint.md)和[两色运动的瞬时下界](clockmass.md)的三维最近邻周期磁化率端点、W、可积二荷牛顿纪录。先在有限周期图上作构造，先取热力学极限再取格距极限。固定有限整数 $N\ge3$，取三个不同真实颜色 $X,Y,Z$，各乘 $\sqrt2$。取一份非零非负光滑紧支磁窗 $f$，一座有内部且离开其支撑的紧盒 $K$。

## 结论

取非零非负光滑母窗 $h$ 支在 $Q_1$ 内，取非零非负光滑母窗 $g$，在固定外环带上。对 $p\in K$ 及 $l>0$，置
$$
      h_l(x)=l^{-3}h((x-p)/l),\qquad
      g_l(x)=l^{-5/2}g((x-p)/l).
$$
$f,g_l$ 用 $R$ 级磁单位，$h_l$ 用 $R$ 级时间单位。故 $Y(g_l)$ 的极限方差是常数，$G*g_l$ 在小盒上为 $l^{-1/2}$ 级。按[两轴开边](sign.md)对三轴各开一套边，块分别记作 $C,D,E$，磁质量记作 $u,v,w$。令
$$
     U_l=\sum_{C,D}u_C(f)v_D(g_l)L^{XY}_{CD}(h_l),\qquad
     V_l=\sum_{C,E}u_C(f)w_E(g_l)L^{XZ}_{CE}(h_l).
$$
则
$$
       \boxed{\qquad
          \liminf_R\mathbb E\int_K U_l V_l\,dp\gtrsim l^{-3/2}
                      \quad(0<l\ll1).
                       \qquad}                                      \tag{1}
$$
这里用同一时刻的原图测度。两项的共同轴在外窗，另外两根实轴同时用近窗。尚未用固定正距的另一份外窗代替 $g_l$。

## 只选共同轴的大块

写 $T_l^{XY}=m_R^{-1}\sum_i h_l(i/R)X_iY_i$，另两色同理。由高斯联合极限，
$$
             \lim_R\mathbb E U_l
                =\alpha\int h_l (G*f)(G*g_l)\asymp l^{-1/2}.
$$
取光滑 $h_0\ge0$ 在 $Q_4$ 上不小于一，写 $\phi_l=l^{-3}h_0((\cdot-p)/l)$。选择常数 $\delta>0$ 足够小、$A$ 足够大，只保留满足
$$
             \delta\le u_C(f)\le A,\qquad
                       u_C(\phi_l)\ge\delta l^{-1/2}                \tag{2}
$$
的 $X$ 块，所得量加波浪号。则在所有充分小的 $l$ 上
$$
                   \liminf_R\mathbb E\int_K\widetilde U_l\,dp
                       \gtrsim l^{-1/2}.                            \tag{3}
$$

先看 $\sqrt l\,U_l$ 的取点测度。与[局部两色式 (1)](joint.md#在一小盒内选交点)相比，$X$ 端仍为 $l^{-1/2}[f]_R$，$Y$ 端改成 $[g_l]_R$。在以 $lR$ 重新取单位时后者正是一份固定小尺度外窗。该证明给出的 $X$ 轴局部质量结论不变，说明三处尺度依赖。

* 在[局部误差 (2)](joint.md#一份局部误差平方)的反射中，$Y$ 端直接用未投影的有界范数，$X$ 端仍有 $\sqrt l$ 的节省，使用[双线性预测 (2)](box.md#双线性预测)。这里 $g_l$ 可以与投影盒相交。
* 两条参考桥的估计只用终端势在小尺度单位的全空间共同上界，$G*g$ 即有此界。出大盒再回到 $h$ 的次序和费用不变。
* [连通项 (8)](joint.md#连通项的原末图比较)要求的短时排除只对 $X$ 臂使用，$Y$ 臂在切口的势仍有正上下界。

因此最后一条限制删去的归一均值在 $\delta\downarrow0$ 时趋零。$u_C(f)>A$ 的部分可在原非负和中多乘 $u_C(f)^2/A^2$，给定块符号平均后用 $A^{-2}\mathbb E T_l^{XY} X(f)^3Y(g_l)$ 上控。按高斯极限，代价至多 $C l^{-1/2}/A^2$。

对另一边的 $u_C(f)<\delta$，记
$$
             W_C=\int_K\sum_D L_{CD}^{XY}(h_l)v_D(g_l)\,dp .
$$
则
$$
        \mathbb E\sum_C W_C^2
             \le\mathbb E\Big|\int_K T_l^{XY}Y(g_l)\,dp\Big|^2.
$$
先给定开边及绝对值，右端先对 $Y$ 符号取条件均值再取平方的期望，恰给左端。右端的格距极限至多 $C l^{-1}$。为见此，在牛顿场上把 $X Y$ 与 $Y(g_l)$ 作一次内部缩并或保留三次 Wick 项。一次项的磁窗密度至多 $C l^{-1/2}$，支于固定紧集。三次项的平方中若两中心距离 $d\ge C_g l$，三根配对核跨过距离 $d$ 的固定倍数，$g_l$ 的总质量为 $O(l^{1/2})$，故得 $C l\, d^{-3}$。近处由 Cauchy，单中心三次项的二阶矩 $O(l^{-2})$，来自 $G^2$ 局部可积及放缩。合得 $O(l\log(2/l))$。格点到极限对每个固定 $l$ 用正窗包络及高矩。因此按[小块平方和](sign.md#任意小团簇的总贡献)和 Cauchy，
$$
   \limsup_R\mathbb E \sum_{u_C(f)<\delta}u_C(f)W_C
                         \le o_\delta(1)\,l^{-1/2}.
$$
对 $f$ 的零区可先按正包络截断，如[瞬时下界 (4)](clockmass.md#真交点同时看两枚块)。这就给出 (3)。

## 对另外两色用圆周图

固定 $X$ 轴绝对值、$X$ 开边和其余轴中除 $Y,Z$ 以外的所有真实坐标。给定这份资料 $\mathcal A$ 后余下两色为实际半径已定的圆周图。记其单轴二点为 $V$，定义非负窗
$$
             F_i=m_R^{-1}h_l(i/R)x_i u_{C_i}(f)
                                     \mathbf1_{\{C_i\text{ 满足 (2)}\}}.
$$
于是
$$
 B=V(F,g_l)=\mathbb E(\widetilde U_l\mid\mathcal A),\qquad
 H=\mathbb E(Y_F Z_F Y(g_l)Z(g_l)\mid\mathcal A)
                      =\mathbb E(\widetilde U_l\widetilde V_l\mid\mathcal A).
$$
最后一项按两套独立符号平均。只要 $B\ne0$，
$\sum_C u_C(f)u_C(\phi_l)\ge\delta^2/\sqrt l$。这份和的均值是普通二点，在格距极限中有共同常数上界。因此 (3) 用于概率和位置的共同积分给出
$$
               \liminf_R\mathbb E\int_K B^2\,dp\gtrsim l^{-3/2}.    \tag{4}
$$

由[双角式 (2)](cluster.md#固定半径的两窗双角比较)，
$$
           B^4\le4 H\,V(F,F)V(g_l,g_l).
$$
另一方面，圆周条件律的 Ginibre 不等式及 $X$ 块符号给
$$
 \begin{aligned}
    \mathbb E V(F,F)V(g_l,g_l)
       &\le\mathbb E Y_F^2 Y(g_l)^2\\
       &\le C_{\delta,A}\sqrt l\,
               \mathbb E X(f)X(\phi_l)(T_l^{XY})^2 Y(g_l)^2 .
 \end{aligned}                                                      \tag{5}
$$

第二步先按 $F_i F_j$ 展开，条件于绝对值和开边。把 $u_{C_j}(f)$ 换成 $(A/\delta)\sqrt l\,u_{C_j}(\phi_l)$ 后放开两项限制。需要的 $u_{C_i}(f)u_{C_j}(\phi_l)$ 在 $C_i\ne C_j$ 时由 $X(f)$ 与 $X_i$ 同块、$X(\phi_l)$ 与 $X_j$ 同块得到；同块时取四枚标签均落在此块。所有其余项都非负。

(5) 最后一个期望的格距极限为 $O(l^{-2})$。具体地，三枚局部 $X$ 腿中有一枚须配到 $f$，这根核经 $f$ 积分后有界。其余一根内核付 $l^{-1}$。四枚 $Y$ 腿有两根内核，但两份 $g_l$ 的总质量各为 $O(\sqrt l)$，合计又付 $l^{-1}$。同一位置的两根异色核用局部平方可积，或把每色匹配按 Cauchy 分开。故 (5) 的上极限为 $O(l^{-3/2})$。由 (4)、
$$
   \left(\mathbb E\int_K B^2\right)^2
       \le4\left(\mathbb E\int_K H\right)
                 \mathbb E\int_K V(F,F)V(g_l,g_l)
$$
及非负性，得 (1)。

若只在 (5) 中把另外两色的腿改成固定外窗，费用依然是 $O(l^{-3/2})$。但 (4) 左端的直接下界仅有 $l^{-1/2}$ 级，故双角比较不能直接推出两种外窗供给的交量有发散下界。
