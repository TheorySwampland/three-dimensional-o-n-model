# 端簇的两色磁化质量在相交处互相奇异

**原格研究推导，待复核。** 取[两环夹层](matching.md#结论)的 $V,s,\mu$ 和[各端号先验独立公平](tracehit.md#结论)的 $P_*$。$S$ 为紧含于夹层的一张有界立方壁，也可以取有限张平面片或有界体窗。设其维数为 $k=2$ 或 $3$，只用相应一类。令 $n$ 为每物理单位的格步，$a_n^2=g_n$，$b_n$ 为[真二荷单位](../aperture/kernel.md)。$Z=X,Y$ 各指定一枚本色端 $i_Z$。给 $V$ 后的零场核记 $\mathbb P_Z$。

## 结论

定义两组非负测度，限于 $S$：
$$
    \begin{aligned}
       \Lambda_Z(B)&=\frac1{n^k a_n}
                      \sum_{v\in B}|Z_v|
                             \mathbf1_{\{v\leftrightarrow i_Z\}},\\
       \lambda_Z(B)&=\frac1{n^k a_n}
                 \sum_{v\in B}|Z_v|
                         \langle\sigma_v\sigma_{i_Z}\rangle_{\mathbb P_Z}
                    = E_{\mathbb P_Z}\Lambda_Z(B).
    \end{aligned}
$$
$\Lambda_Z$ 用一份本色 FK，$\lambda_Z$ 只看 $V$。取网宽 $w\ge1/n$ 的 $O(w^{-k})$ 个网盒 $B$ 覆盖，盒可固定倍放大，位置预先指定。$w$ 至多为一个由余量确定的小常数。则有 $\alpha>0$，
$$
    \boxed{\quad
          E_*\sum_B\sqrt{\lambda_X(B)\lambda_Y(B)}
                       \le C w^{\alpha/2}.
         \quad}                                                     \tag{1}
$$
对任一色或两色可换成 $\Lambda_Z$，这时在 $P_*$ 的两份零场核上各自开边。同样可用 $\mu$ 后另抽的零场开闭。$C$ 可依赖固定几何，$\alpha$ 取[二荷严格幂 (1)](../aperture/kernel.md)的指数。对伸缩不动的磁聚点，先送格距而固定 $w$，右边还可用
$$
                        C_P w^{L_2/2-\Delta},
$$
$L_2$ 为[磁权二的底能](../pairball/charge.md#结论)。

因此在相应联合弱极限内，上述两种测度的任何第一色版本都同任何第二色版本互相奇异。也可以在 $\mu$ 的**原端号**上读取实际开簇，仍有这份结论，允许取全部第一色端簇与全部第二色端簇之和。这里没有说各自的闭支撑互不相交，见[四个交集仍有连续统](../flux/contact.md#结论)。

## 两种端的响应只用一份二荷

令
$$
       M_B=\frac{1}{n^k a_n}\sum_{v\in B} z_v,\qquad z_v=X_v+\mathrm i Y_v .
$$
给 $V$ 后两套符号独立，因此
$$
    E_*[\lambda_X(B)\lambda_Y(B)]
       =\tfrac12 E_*\big[\sigma_{i_X}\sigma_{i_Y}\,
                                          \Im M_B^2\big].           \tag{2}
$$
右边的 $X$ 和 $Y$ 采用**同一张**格点窗，故混合项中没有总权为零的部分。

每盒取 $l\asymp nw$，外盒半径 $R\asymp n$ 使后者连外邻仍在普通夹层，$R$ 至少为 $l$ 的充分大倍。将外盒壁和外部自旋全给出，余下是普通 XY 的内核，两枚端号已定。由[任意角的全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)和[两枚近腿的全正估计](../aperture/kernel.md#两阶接线)，
$$
                \big|E_*[z_v z_{v'}\mid\text{外盒及以外}]\big|
                                     \le C b_R g_l/b_l
                                             \qquad(v,v'\in B).
$$
这里外盒指其边界层。由 (2) 和格点个数上界，
$$
      E_*[\lambda_X(B)\lambda_Y(B)]
            \le C w^{2k}\frac{b_R}{b_l}\frac{g_l}{g_n}
            \le C' w^{2k+\alpha}.                                 \tag{3}
$$
若固定 $w$ 后先取磁聚点的极限，用[真二荷单位之比 (3)](../pairball/charge.md#固定场的二荷率)和普通两点比即可得到 $2k+L_2-2\Delta$ 幂。逐盒 Cauchy 给 (1)。任一色换成实际测度时，(3) 仍保持，因为两色给定 $V$ 后独立。最后按[两环全正端的密度比较](tracehit.md#两环试验与删边)，对每份环记录，$\mu$ 的 $V$ 边缘由 $P_*$ 的相应核乘环记录的有限参考及固定常数上盖。

## 分割与极限

令 $\lambda_Z$ 对本色全部端相加，$\Lambda_Z$ 也相应地相加，端所在簇合并时允许重复。有限和仍有 (1)。按每格中较小的 $\lambda_Z(B)$ 选本色，平手任取，选取只读 $V$。若 $A_Z$ 是选给本色的格之并，则在 $\mu$ 后补零场开闭时
$$
 \begin{split}
    E\sum_Z\{\Lambda_Z(A_Z)+\lambda_Z(A_Z)\}
       &\le 2 E\sum_B\min(\lambda_X(B),\lambda_Y(B))\\
       &\le C w^{\alpha/2}.                                      \tag{4}
 \end{split}
$$
同样可以只按 $V$ 选择后，对各色任意固定份条件重抽一起使用。改用原端号 $s$ 的条件核，仍有 (4) 左端随 $w\downarrow0$ 在迭代极限中依概率趋零。确实按[端号概率下盖 (3)](matching.md#单端不能产生一侧相反另一侧同号)先截去小原子，余下只付固定因子。

总质量紧，因为每枚端的响应期望用一次全对齐比较和[全正一荷](../aperture/kernel.md#两阶接线)至多为常数。$S$ 上任意给定的开盒有限覆盖，也可在 (1) 用实际测度及响应测度各自之和。对联合极限的 $(\xi_X,\xi_Y)$，以 $\rho=\xi_X+\xi_Y$ 写
$$
         \int\sqrt{\frac{d\xi_X}{d\rho}\frac{d\xi_Y}{d\rho}}\,d\rho
                      \le \sum_B\sqrt{\xi_X(B)\xi_Y(B)} .
$$
用开盒覆盖时右侧关于弱收敛下半连续，故 (1) 的上盖传到联合极限。送 $w\downarrow0$ 令左边为零。若给原端号，可先将右边截到一。截去小条件概率的损失任意小，在余下部分乘上固定因子再送 $w$ 即可。也可对 $S$ 的有限厚度内的体窗使用同一证明，按支撑维数 $k=3$ 计。

在未加原端号的联合极限内，(1) 还给出逐档比值。以 $\xi_X$ 为基准，对二进格 $B$ 和它的固定倍开扩大 $B^+$，有
$$
    \sum_j E\sum_{B:\ w=2^{-j}}
          \xi_X(B)\,\mathbf1_{\{\xi_Y(B^+)>w^\delta\xi_X(B)\}}
                 <\infty,\qquad 0<\delta<\alpha .
$$
这是用 $w^{-\delta/2}\sqrt{\xi_X(B^+)\xi_Y(B^+)}$ 上盖单项。故在 $\xi_X$ 几乎每一点，所在格有上述相对小量。给原端号时，可在同一子列上同时取未加原端号的极限，截原子给前者对后者的绝对连续，故这份几乎处处结论也保留。不能只因两测度互相奇异就把一色的闭支撑同另一色的闭支撑分到正距两侧。
