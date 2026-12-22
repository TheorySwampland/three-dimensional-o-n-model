# 按任意整环事件筛选后的余图

取[整条轨迹定理](trajectory.md)的三维有序点、任意有限 $N\ge2$，本页先取 $a>0,\ h=a/(\alpha R^2)$。设 $X$ 为场轴，$Y$ 为任一横轴。给每枚有限闭环独立均匀着 $N$ 色，保留颜色的图也可由各坐标分别展开得到。场腿开链只用 $X$。只取体极限以后才送 $R\to\infty$。以下为研究推导，待复核。

记 $c=m^2/(2d)$，$\Phi$ 为协方差 $c G_a$ 的单轴高斯场，$G_a=(-D\Delta+a)^{-1}$。写
$$
        W(V)=\frac1{2c}\int V:\!\Phi^2\!:,\qquad
        K_Y(V)=R^{-2}\sum_b V_b\big(k_{b,Y}-\mathbb E k_{b,Y}\big)
$$
其中 $k_{b,Y}$ 为 $Y$ 色格步数，$V$ 为实光滑紧支窗，按边中点采样。$\mathcal P$ 是有序的 $k$ 枚互异有限闭环的表，$k$ 固定。记 $l_\mathcal P=\sum_{P\in\mathcal P}l_P$，每一格步时间 $R^{-2}$。允许任意实筛选 $A_R(\mathcal P)$ 读各枚微观环的完整行进次序，不读颜色及同边编号，要求对某个固定非负光滑紧支 $w$，
$$
                   |A_R(\mathcal P)|\le C\prod_{P\in\mathcal P}l_P(w)^2 .
$$

## 结论

以下和只选 $Y$ 色的互异环表，按未选环时的均值中心化。对每个整数 $n\ge0$，
$$
 \boxed{\quad
   \mathbb E\sum_{\mathcal P:Y}^{\ne} A_R(\mathcal P)
                      [K_Y(V)-l_\mathcal P(V)]^n
          =\mathbb E\sum_{\mathcal P:Y}^{\ne} A_R(\mathcal P)
                         \ \mathbb E W(V)^n+o(1).
       \quad}                                                        \tag{1}
$$
误差对共同上界内的筛选一致。特别可在给定整张被选环表后，把余图矩的误差先取绝对值再按环权平均。可极化成多份 $V$ 的混合矩。

## 一　换色和取磁腿

逐枚把被选的 $Y$ 闭环改为 $X$ 闭环。给定无色图后有限环独立均匀着色，因而 (1) 左边恰为
$$
                \mathbb E\big[H_X K_Y(V)^n\big],
            \qquad H_X=\sum_{\mathcal P:X}^{\ne} A_R(\mathcal P).
$$
只改闭环，不动任何场链。由[平方和的矩 (3)](dose.md#二删量的紧性和矩)，$H_X$ 在任意固定阶范数有界。

保留 $X$ 色整数流、配对及其场腿，同时保留原自旋的 $Y$ 轴。这个联合律为正。确实给定 $X$ 轴以外的投影和 $|X_i|$，只对 $X$ 符号及场展开，约束为各点偶度，再均匀配对。其余坐标随后照常展开即还原全图。对任一固定磁窗多项式 $J$，有
$$
           \mathbb E[H_X J(Y_R)]
                    =\mathbb E H_X\,\mathbb E J(\Phi)+o(1),
             \qquad Y_R(g)=R^{-5/2}\sum_i g(i/R)Y_i.                \tag{2}
$$
先取端窗均非负的单项式。按每种配对在 $Y$ 轴上插入普通桥，再按[整链选择 (4)](trajectory.md#一以整条场链取代新路)从原图以不同的场链换出这些桥。该操作不改变任何 $X$ 闭环，包括它们的全部行进次序。于是配对 $\Lambda$ 的贡献为
$$
                         \mathbb E[H_X\,\mathcal E_\Lambda^*(1)] .
$$
由该文 (3) 的二阶收敛，经验量可换为 $\prod_{(g,l)\in\Lambda} c(g,G_a l)$，即高斯配对项。奇次为零，有号窗按差处理。固定 $R$ 的有限图传递可先限制被选的环和场链为有限长的局部表，再用[开闭识别](../ordering/finite.md)、局部计数高矩和固定 $R$ 的磁窗界。对固定 $R$，即使环很长，所用上界也只含支撑内的计数。

## 二　保留横色的全部键

写
$$
             V_Y(V)=\beta R^{-2}\sum_{b=ij}V_b
                             (Y_iY_j-\nu_h(Y_iY_j)).
$$
由[局部二次极限 (1)](../ordered/hessian.md)，$V_Y(V)$ 与 $Y_R$ 联合趋于 $W(V),\Phi$，包含全部混合矩。三个键方向的 Hessian 贡献之和给 $d/m^2=1/(2c)$。故 $V_Y(V)^n$ 可在二阶范数下用固定磁多项式逼近，误差在 $R\to\infty$ 后任意小。确实先把极限 Wick 平方各腿平滑，再以有限和代替积分。协方差在紧集上平方可积，给高斯二次式的均方逼近，固定高阶用二次高斯矩界。对逼近误差的平方再用联合矩收敛即可。将 (2) 用于这些多项式，就有
$$
                  \mathbb E[H_X V_Y(V)^n]
                         =\mathbb E H_X\,\mathbb E W(V)^n+o(1).
$$

最后在 $Y$ 色的键上作强度替换 $\beta\mapsto\beta\exp(tV_b/R^2)$，中心化用 $\mathbb E k_{b,Y}=\beta\nu_h(Y_iY_j)$。$H_X$ 只读另一色，故微分后 $K_Y(V)^n$ 对应 $V_Y(V)^n$ 加接触项。每个含 $j\ge2$ 次同键微分的因子
$$
                        \beta R^{-2j}\sum_{b=il} V_b^j Y_iY_l
$$
绝对值至多 $C_j R^{3-2j}$。由 $V_Y$ 和 $H_X$ 的矩界，全部接触项都趋于零。换回颜色即得 (1)。这里用到了正场图中大量真实场链的平均，尚未在严格零场作同样的换腿。
