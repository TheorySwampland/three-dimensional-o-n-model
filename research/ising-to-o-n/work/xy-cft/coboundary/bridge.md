# 用一个指数平均替代生成元核心

**条件推导，待复核。** 在[球面磁迹](trace.md)的前提下，另设真球环有 Markov 分隔，取[完整接缝](../virial/step.md#命题) $\mathcal G$ 及其实 Hilbert 空间 $\mathcal H=L^2(\mathcal G)$。以 $U_t$ 表整个磁场在对数半径增加 $t$ 时的尺度作用，约定 $U_t X_0(f)=X_t(f)$。记
$$
       T_t=E[U_t\,\cdot\mid\mathcal G]\big|_{\mathcal H}
       \quad(t\ge0),\qquad
       R=\int_0^\infty e^{-t}T_t\,dt,\qquad
       B_h=(T_h-T_h^*)/(2h) .
$$
$T_t$ 是强连续 Markov 压缩半群，由塔性质和接缝分隔得到，$T_t^*$ 用 $U_{-t}$。设 $\mathcal P$ 为单球面光滑磁迹窗的多项式。这里只用 $\mathcal G$ 的完备性，不预设其由 $\mathcal P$ 生成。

## 判据

以下三项足以推出全部磁矩及场律共形协变。

* $\mathcal P$ 在 $\mathcal H$ 中稠密。
* 沿某个共同序列 $h_j\downarrow0$，对每个 $P\in\mathcal P$ 有
$$
       \sup_j\big(\|B_{h_j} P\|_2+\|B_{h_j} R P\|_2\big)<\infty .      \tag{1}
$$
* 对一枚固定实分量的一次磁窗 $X=X_0^1(f)$，允许改变 $f$，有
$$
             \lim_{h\downarrow0}\langle P,B_h X\rangle=0
                     \quad(P\in\mathcal P).                             \tag{2}
$$

第一项可只要求磁迹生成接缝，指数矩给相应多项式稠密性。第二项只测前后两次条件预测的**差**，没有任一侧的强导数要求。第三项只须按 [单腿公式 (6)](trace.md#导子) 在两两分离的球面磁窗上测，也可由[局域奇通道](odd.md)的条件推出。三项在 XY 尚未无条件取得。

## 证明

记 $A$ 为 $T$ 的生成元，$R=(1-A)^{-1}$。第一项使 $R\mathcal P$ 在 $\operatorname{Dom}A$ 的图范数下稠密。确实 $AR=R-I$，且 $T$ 的压缩性给 $\|R\|\le1$。这不要求 $\mathcal P$ 本身含于 $\operatorname{Dom}A$。

由内部旋转，(2) 给两种一次腿。用[导子公式 (2)](trace.md#结论)得到 $\langle Q,B_h P\rangle\to0$ 对任意 $P,Q\in\mathcal P$。由 (1) 第一部分及稠密性，
$$
                   B_{h_j}P\rightharpoonup0 .
$$
故 $\langle Q,B_{h_j} R P\rangle=-\langle B_{h_j}Q,R P\rangle\to0$，再用 (1) 第二部分，得到 $B_{h_j}RP\rightharpoonup0$。于是
$$
  0=\lim_j 2\langle RQ,B_{h_j}R P\rangle
   =\langle RQ,A R P\rangle-\langle A R Q,R P\rangle .
$$
由图范数逼近，$A$ 对称。也可直接代入 $A R=R-I$，得 $\langle RQ,P\rangle=\langle Q,R P\rangle$，即 $R$ 自伴。由 $I-A$ 满射和对称性，$A$ 自伴，故 $T_t=T_t^*$ 对所有 $t\ge0$。此时[一步交换判据](../virial/step.md#命题)的 $d(s)$ 恒为零，完成证明。更直接地，任意有限组半径上的磁迹联合律在反向下不变，真实径向积分恢复体场，因此单位球反演协变。

## 两个条件的读法

若另知 $\operatorname{Dom}A\subset\operatorname{Dom}A^*$，(1) 第二部分自动成立。这个包含本身不能由径向尺度平稳推出。对于 $P$ 为非常数一次窗，由[二点尖点](trace.md#导子)知 $\langle P,(1-T_h)P\rangle/h\to\infty$，即使 $T$ 已经自伴也如此。这说明改为在 $R\mathcal P$ 而非 $\mathcal P$ 上比较生成元是实质性区别。

(1) 中两类可测量的变量分别为
$$
 E[(U_h-U_{-h})P\mid\mathcal G]/(2h),
 \qquad
 E[(U_h-U_{-h})E[\int_0^\infty e^{-t}U_tP\,dt\mid\mathcal G]
                                      \mid\mathcal G]/(2h).
$$
前一类是一次真接缝预测，后一类多一次对完整外半径数据的预测。两次条件化的次序不能交换。由于都可用 Hilbert 投影，平方范数可用 $\sup_H(2E[HZ]-E[H^2])$ 计算，$H$ 只跑接缝测试。若需用正厚度环带，则每次先在固定 $h>0$ 取递减环带，逆向鞅给出接缝极限。先取格距再取厚度或使用格点完整接缝作上界，必须另说明测量空间的逼近，不得将未经观测的微观信息与连续磁迹等同。
