# 正交色亏损的有序簇比较

**研究推导，待复核。** 有限零场铁磁 XY，自旋 $X_i+\mathrm iY_i$，允许每点有固定非负单位。用 $G$ 表单色二点。给任意带标号的位置表 $I$，同处的标号仍相异，写
$$
 M(I)=\mathbb E X_I,\quad X_I=\prod_{i\in I}X_i,\quad
 L_{ab}(I)=\mathbb E[(G(a,b)-Y_aY_b)X_I].
$$
$a,b$ 是非负窗。目标是在[换层](replacement.md)的全部次数里，留下两枚标号付真正的正交色四阶量。余下磁矩在一份随机图上读取。

## 比较

置 $r=(|X_i|)_i$，给定 $r$ 后，按水平符号的 Ising 模型取 FK 簇表 $\omega$，用 $\xi=(r,\omega)$ 表环境。定义
$$
 M_\xi(I)=\prod_{i\in I}r_i\,
    \mathbf1\{\text{每个簇内的标号数为偶数}\},\qquad
 C_\xi(i,j)=r_i r_j\mathbf1_{i\leftrightarrow j}.
$$
这是给定环境的水平矩与二点。两个表只按标号拆分，位置可重合。对 $G(a,b)>0$，存在同一对有序环境 $\xi^-\le\xi^+$，使 $\xi^+$ 有原律，且对所有 $I$，
$$
\begin{aligned}
 L_{ab}(I)&=G(a,b)\,\mathbb E[M_{\xi^+}(I)-M_{\xi^-}(I)],\\
 0\le L_{ab}(I)&\le
  \sum_{\{i,j\}\subset I}\mathbb E\big[ A_{ij}
                                      M_{\xi^+}(I\setminus\{i,j\})\big],
 \\
 A_{ij}&=G(a,b)\,[C_{\xi^+}(i,j)-C_{\xi^-}(i,j)]\ge0,\qquad
   \mathbb E A_{ij}=L_{ab}(i,j).
\end{aligned}                                                       \tag{1}
$$
两枚标号的费用没有倍数。$G(a,b)=0$ 时 $L_{ab}$ 恒零。

**证明。** 给定振幅，两色符号独立。$H(r)=\mathbb E[Y_aY_b\mid r]$ 非负且随 $r$ 下降，$r$ 的律满足 FKG 格条件，见[振幅的相反单调性](../../os/cluster.md#分量不等式)。故 $H/G(a,b)$ 重加权的振幅律被原律随机支配。取有序耦合。水平 FK 的边参数按 $r$ 增大而增大，给定其余边后，条件开边率若两端已连通则为 $p$，否则为 $p/(2-p)$。所以可取两张图有序，用同一均匀变量逐边更新再取平稳极限即可。第一行因水平矩在此条件下不读垂直符号而成立。

固定一对有序环境。当上图 $\omega^+$ 有奇簇时下图亦有，差为零。当两图都只有偶簇时，按下图簇内任取一个配对，使用
$$
      \prod u_e-\prod v_e\le\sum_e(u_e-v_e)\prod_{d\ne e}u_d,
                  \qquad 0\le v_e\le u_e ,
$$
其中 $u_e,v_e$ 为两图的 $C$，即得第二行。若下图有奇簇而上图没有，必有两枚标号分属下图的不同奇簇，在上图连通。单用这一对已取到整个乘积。末式取两枚标号。由条件独立，$G(a,b)=0$ 时 $H$ 恒零。以上也允许退化的振幅与边。

## 另一种二次探针

可将 $Y_aY_b$ 换成任一逐项非负核的二次型 $Y B Y$。还可将 $H(r)=\mathbb E[Y B Y\mid r]$ 先减去均值，再截到 $[-T,T]$，随后加 $T$ 使之非负。以此新 $H$ 代替上节的振幅权，$G(a,b)$ 换为 $\mathbb E H\le2T$，$L$ 换为 $\mathbb E[(\mathbb E H-H) X_I]$。此时对每张表有
$$
         0\le L(I)\le\mathbb E[(\mathbb E Y B Y-Y B Y) X_I].
                                                                    \tag{2}
$$
事实上原始振幅权和截断权之差仍随 $r$ 下降，而 $\mathbb E[X_I\mid r]$ 上升。两次用 FKG 即得。

点权 $v_{ij}\ge0$ 时记 $A(v)=\sum v_{ij}A_{ij}$。对第一节或截断后的第二节，给定 $1\le p<\infty$，
$$
 \|A(v)\|_p\le
   (h+h^{1-1/p}\|H\|_\infty^{1/p})
       \|X v X-\mathbb E X v X\|_p,\qquad h=\mathbb E H.               \tag{3}
$$
这是因为 $\sum v_{ij}C_\xi(i,j)$ 是 $XvX$ 的条件期望，减去未增权的同一个常数后分别估计两项。$H$ 无界时可将第二项换成
$h^{1-1/p}\|H\|_2^{1/p}\|X v X-\mathbb E X v X\|_{2p}$，由 Cauchy 得到。对未截断的宽窗 $a,b$，该式没有要求 $H$ 的逐点上界。

例如在[高斯辅助层](hybrid.md)的原格磁单位中，$v=w G_R w$，$w$ 为非负有界紧支窗，核乘积与求和均带体积元。则
$$
            \|X v X-\mathbb E X v X\|_p\lesssim_p1                  \tag{4}
$$
允许 $H_R\to\infty$。确实用[偶磁词消去 (1)](../concentration/parity.md#双副本差)，对独立两份二次型之差的偶次矩展开，每一对内部标号均不能直接配对。故只需估计长度至少四的圈，沿圈依次取 $v,G_R$。这些圈用局部四次 Schatten 范数和算子范数控制，见[四次迹 (7)](matching.md#高斯图中未一致的费用)。最后用 Jensen 及较大的偶数。这里正用到 (3) 中减去共同常数，单独的 $X v X$ 不一定有界。

## 按重叠次数求和

在非负表 $U$ 上用[两个正级数的记号](replacement.md#两组非负级数)。若 $t,w\ge0$，逐项由 (1) 得
$$
 \begin{aligned}
   [L_{ab},U]_t
     &\le \tfrac12 t^2\iint w_i w_j\,
             \mathbb E\left[A_{ij}[M_{\xi^+},U_{ij}]_t\right]di\,dj,\\
   [L_{ab;f},U]_t
     &\le t\int w_i\,\mathbb E\left[A_{fi}[M_{\xi^+},U_i]_t\right]di
     +\tfrac12 t^2\iint w_i w_j\,
             \mathbb E\left[A_{ij}[M_{\xi^+;f},U_{ij}]_t\right]di\,dj .
 \end{aligned}                                                       \tag{5}
$$
这里 $f$ 是另添的非负水平外窗，$U_{ij}(I)=U(I\sqcup\{i,j\})$，$A_{fi}$ 对外位置按 $f$ 求和。若用格点体积元，第一节中的求和在此也带相同单位。每项都保留了环境与二点增量的相关性，没有将余下各标号直接换为无条件的高斯配对。
