# 四分量的无易轴平面记录上，条件易轴有序

**研究推导，待复核。** 取三维最近邻 $N=4$，$m_*(\beta)=0$，$\beta\in\mathcal D_4$。令 $P,Q$ 为两张正交坐标平面，$X$ 为 $P$ 内一根坐标。固定 $0<q<\beta$，用真实零场作用
$$
                \beta\sum_{ij}P_i\cdot P_j
             +(\beta-q)\sum_{ij}Q_i\cdot Q_j
$$
抽取 $a_i=|P_i|^2$，无单点势。记抽表律的任意偶周期局部聚点为 $\lambda_q$。给定 $a$ 后只改第一块角图，$X_i=\sqrt{a_i}\cos\theta_i$，取
$$
           \beta\sum_{ij}\sqrt{a_i a_j}\cos(\theta_i-\theta_j)
                                 +\sum_i(u X_i^2+h X_i).
$$
记 $g_x(a;u,h)$ 为这个角图按自由边界穷竭的 $X_x$ 均值。则对任何固定 $u>0$，
$$
           \boxed{\qquad
                \lim_{h\downarrow0}\lambda_q g_0(a;u,h)>0.
                \qquad}                                             \tag{1}
$$
结论是记录平均的自发磁化。未预设抽表的平移遍历性。这里保留了实际抽表中第二平面的任意小减键，并在**冻结后**加入任意小的活动平面易轴。尚未撤掉这两项，也未通过改变实际抽表温度得到原各向同性模型有序。

## 从符号图取正下界

可设 $u\le1$。先取 $t=u/4$，再取 $0<v,b\ll u$，数值在下文选择。在偶周期上按上述作用抽 $a$，再按给定表的无场角图另加
$$
              \sum_i (t X_i^2+v c_i^2),\qquad c_i=|\cos\theta_i|,
$$
抽 $c$。以 $r_i=\sqrt{a_i}c_i$ 为记录，给定它后再做符号 Ising。该表满足[固定小盒判据](iterate.md#结论)的两项前提。第一项来自给定所有 $a$ 时各点角先验的局部密度比界，以及 $a$ 对均匀平方先验的同样界。第二项正是[两次抽表后的下尾](sign.md#结论)。因此升至 $(\beta+b)r_i r_j$ 后，有某个 $c_*>0$ 使对每个固定 $h>0$，
$$
        \liminf_{\Lambda}
           \mathbb E\big[r_0\langle\sigma_0\rangle_{(\beta+b)r,\,hr}\big]
                    \ge c_* .                                      \tag{2}
$$
下标 $(\beta+b)r$ 表示每条边使用两个端点的乘积。

## 归还增强

固定 $a$，在原角图只将 $X$ 的键强提升到 $\beta+b$，同时施加 $hX_i$。在给定 $c$ 后，$X$ 的符号正是 (2) 的符号图。新角图的 $c$ 律支配 (2) 中抽取它的律，由两份符号配分的格条件和第一种符号配分比的单调性。带振幅的单位号均值也随 $c$ 增加，故这个角图的 $X_0$ 均值在抽表平均后仍有 (2)。

记 $T(\gamma,t,v)$ 为 $X$ 键为 $\gamma$、其它参数如上且 $0<h\le1$ 时的角图 $X_0$ 均值，横轴边仍用 $\beta$。按 $a$ 平均记为 $\overline T$。在 $\beta\le\gamma\le\beta+1,\ 0\le t,v\le1$ 有
$$
      0\le\partial_\gamma T\le C_1\partial_v T,\qquad
               0\le\partial_v\overline T\le C_2\partial_t\overline T .
$$
这是[归还两个增量 (3)](pair.md#归还两个增量)在一次磁化上的版本。首式的局部标量比较允许非负场，仍由带 $\gamma\sqrt{a_i a_j}$ 因子的单边上界给出。次式中 $X_0$ 及纵场都是非负系数余弦和，故对增加一处 $a_i$ 的非负幂级数比较不变。

取 $v,b>0$ 小到 $v+C_1 b\le1$ 且 $t+C_2(v+C_1 b)\le u$。先降 $\gamma$ 同时增 $v$，再将 $v$ 降到零同时增 $t$，由两式得
$$
           \liminf_\Lambda\overline T(\beta,u,0)\ge c_* .
$$
这里的常数统一于小场，允许依赖固定的 $q,u$。

## 自由图与抽表平均

任取周期局部聚点。对每个固定的 $0<h\le1$ 用[平均后截断 (3)](frozen.md#送到自由图)，把周期场 $h/2$ 的均值改为自由盒场 $h$ 的均值，只损失 $C/(Rh)$。先送周期至该聚点，再送自由盒半径 $R$ 至无穷。最后撤去正场，由 Ginibre 单调及上面的统一正下界，证明 (1)。
