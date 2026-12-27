# 物理算子的磁压缩为零时，真空壁切口消失

**原格至极限推导，待复核。** 三维最近邻零场自由 XY 于 $\beta_\chi$。在任一方差单位磁场收敛列上，取格距 $1/n$ 和自由超滤 $\mathscr U$，沿用[任一聚点的面角表示](../armmotion/subsequence.md)。$\mathcal H$ 是磁场反射空间在整面 Hilbert 超积中的像，$\mathcal K$ 为包含它的[物理真空生成空间](../cofinal/open.md)。不要求 W、共形性或物理空间等于磁空间。

## 结论

设 $A_n$ 为 $D_h=Q_h\cap\Pi$ 上的量子收缩，$\Pi$ 为一张时零整面，$h/n$ 趋于有限正数。令 $l/n$ 趋于有限数，$l\ge8h$。在整面概率表示中要求
$$
       \lim_{\mathscr U}\|A_n\xi_n\|_1=0
            \quad\text{对每个 }[\xi_n]\in\mathcal H .              \tag{1}
$$
特别，若 $A_n$ 在 $\mathcal H$ 上强实现一枚物理算子 $A$，且 $P_{\mathcal H} A P_{\mathcal H}=0$，则 (1) 成立。这里的强实现要求 $[A_n\xi_n]=A[\xi_n]\in\mathcal K$，于是可用[整面稀有尾 (5)](../hitting/margin.md#正交余量只能落在整面稀有事件上)及[各个聚点的版本](../armmotion/subsequence.md#对局域代数的结论)。这包括任一非平凡物理特征标的算子，对应紧群在 $\mathcal H$ 上恒等。只知道算子的弱压缩为零并不直接给出 (1)。

令 $X$ 是 $D_h$ 的真角，$Z$ 是余下零面全部真角，$S,T$ 是 $\partial Q_l$ 的开上、下两半真角。把[真切口](slit.md)关于 $Z,S,T$ 的有号或复测度记为 $\nu_{A_n}$，公式见[半壁乘积检验](../surplus/sign.md)。则
$$
         \boxed{\quad
         \lim_{\mathscr U}\|\nu_{A_n}\|_{\rm TV}=0,\qquad
         \lim_{\mathscr U} E|\operatorname{Tr}(L_l A_n)|=0 .
         \quad}                                                     \tag{2}
$$
$L_l$ 为[真壁上的迹类算子](matrix.md#真壁上的迹类读数)。两式均用**全格自由态**。第一式还可把整壁的两半改为开上、下侧的全部三维外部记录，因为给定 $Z$ 和两半壁后外角由无插入的条件核续接。第二式就是普通欧氏切口 $Z_{D_h}(A_n)$ 的全格一阶壁预测趋于零。下文没有将全格壁律直接换成 $Q_{4l}$ 自由盒壁律。

## 把一个半壁的预测换成磁向量

令 $F=F(Z,S)$ 为任意模至多一的测试，允许依格距选择。记 $P$ 为给定整面 $(X,Z)$ 的条件期望。对任意 $\varepsilon>0$，有固定有限个 $\xi_j=[\xi_{j,n}]\in\mathcal H$，以及模至多一的系数 $c_{j,n}(Z)$，使
$$
       \limsup_{\mathscr U}
            \left\| PF-\sum_j c_{j,n}(Z)\,\xi_{j,n}\right\|_2
                                                \le\varepsilon .    \tag{3}
$$
磁向量可以对所有 $F$ 共用。关键是系数只用余面，可以与切口对易。

先用[上半壳白报告](raw.md#一张半壳白报告)证明中的[一次分隔 (4)](ramp.md#辅助报告与一次分隔)。取内、外半径约 $l/3,2l/3$，$\Pi$ 上除去 $D_h$ 以外的角预先给出。得到只读上半壳的辅助白表 $D$，使
$$
              I(X:S\mid Z,D)\le\delta ,\qquad
              \operatorname{dist}(\operatorname{supp}D,\Pi)\ge c_\delta l .
$$
给出距离要求的细节。以 $l/3$ 邻近整数作壳单位，$D_h$ 落在半单位孔内。在一次分隔中取大而固定的倍率 $N$，可在 $[N,2N)$ 微调使小盒边长为二幂。只保留该处 (6) 的候选区 $U$ 上的报告；该处 (7) 在子壳内的其它报告只用于证明。按[上半壳取盒](raw.md#一张半壳白报告)，$U$ 完全在上侧且距已知角和上半壳边界至少 $c l N^{-3\beta}$。最薄分隔由上半壁和已知面角共同完成。故仍有上述正距，这里未要求填满半壳。$N$ 随 $\delta$ 选好后再取原格长度充分大。

令 $\widehat F=E[F\mid Z,D]$。先增加 $D$ 再条件平均回整面，Pinsker 和条件 Jensen 给
$$
          \|PF-P\widehat F\|_2^2\le C\delta .
$$
报告使用独立噪声。把它的全部位置装进一只距整面正隙的固定物理长方体 $V$。由[单盒磁分箱 (2)、(5)](../aperture/cube.md#两张表同时保留)，$V$ 的真角与整面之间的联合律，可以先按 $V$ 中固定磁分箱 $B$ 重抽 $V$，使总变差的上极限小于 $\delta$。这里 **只在 $V$ 一端** 重抽，给定原箱后按无条件边缘的箱内分布取样，独立于面角。对 $V$ 位置有微调时把全部报告放进同一只略大的 $V$，见[先分隔再投到磁表](../armmotion/subsequence.md#先分隔再投到磁表)。

在重抽律下 $P\widehat F$ 对应的函数正是
$$
           \sum_j c_{j,n}(Z)P\mathbf1_{\{B=j\}},
$$
$c_{j,n}$ 为给定 $Z$ 的值，按第 $j$ 箱内的重抽及白噪声积分 $\widehat F$ 所得，零概率箱取零。原律与重抽律之间的误差在整面一阶范数至多 $\delta$ 加趋零项，对偶测试可使用整张面。两函数模至多一，故二阶代价至多 $C\sqrt\delta$。每个 $\xi_{j,n}=P\mathbf1_{\{B=j\}}$ 是距面正隙的固定磁准备，可取连续性分箱，故 $[\xi_{j,n}]\in\mathcal H$。先固定充分小的 $\delta$ 得 (3)。

## 对角系数移到另一端

取任意模至多一的 $G=G(Z,T)$。按[两半切口的定义](../surplus/sign.md)，有
$$
            \int F(Z,S)\overline{G(Z,T)}\,d\nu_{A_n}
                   =\langle PG,A_n PF\rangle_{L^2(\pi)} .
$$
以 (3) 的和式替代 $PF$，代价至多 $\varepsilon$ 加趋零项，因为 $A_n$ 收缩，$PG$ 模至多一。每一项共用的 $Z$ 在量子片以外，故
$$
        |\langle PG,A_n c_{j,n}(Z)\xi_{j,n}\rangle|
                          \le \|A_n\xi_{j,n}\|_1 .
$$
先沿超滤取极限再令 $\varepsilon\downarrow0$，由 (1) 得乘积测试上确界趋零。最后使用[共享高斯符号 (1)–(2)](../surplus/sign.md)及[对角积分的一致界](slit.md#结论)得 (2)。此步从乘积测试到总变差不需要以格点个数或核秩放大误差。
