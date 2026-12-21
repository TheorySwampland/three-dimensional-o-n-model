# 三、四分量中给一条任意弱外腿以后，两块振幅分别能看见什么

**研究推导，待复核。** 有限图、零场、非负有限边强，单位球面 $O(N)$，$N=3,4$。拆成两个维数不超过二的正交块，第一块平方振幅为 $r_i$，另一块为 $1-r_i$。相对每个 $r_i$ 的乘积 Beta 先验，振幅密度为两块角度配分之积，满足 FKG 格条件，见[振幅和单调差](../../os/vector/cluster.md#振幅单调差与正链权)。给定 $r$ 时两块独立，各自为乘入振幅的 Ising 或 XY。每块各取一个实际坐标 $X,Y$。$X_g=\sum g_i X_i$，$Y_g$ 类似，测试均非负。对一列偶数个测试 $\mathbf g$ 写
$$
     U_{\mathbf g}(r)=\mathbb E[\prod X_{g_i}\mid r],\qquad
     V_{\mathbf g}(r)=\mathbb E[\prod Y_{g_i}\mid r].
$$
则 $U$ 非负递增、$V$ 非负递减。块内的两份同轴乘积满足非负协方差。对 Ising 用 Griffiths，对 XY 先固定块内两轴的相对平方振幅，用两份 Ising、相对振幅格条件及 Griffiths 即得。增加某轴的测试振幅也保持相应不等式。

给定 $f$ 归一为 $\langle X_f^2\rangle=1$。$w$ 是任意非负源，$W=\langle X_w X_f\rangle>0$ 可任意小。置
$$
    d=1-\langle X_f^4\rangle/3,\qquad
    L=U_{(w,f)}/W,\qquad d\mathbb P^+=L\,d\mathbb P ,
$$
其中 $\mathbb P$ 是振幅律。$L$ 为递增的概率密度。$d$ 为单窗四点亏损，非负。以下均是有限图比较，不假设有序或临界。

## 一根外腿的高阶相对估计

对所有整数 $m\ge0$，
$$
  1-m\sqrt d-\binom m2 d
      \ \le\ \frac{\mathbb E X_w X_f^{2m+1}}{(2m+1)!! W}\ \le1 .
                                                                      \tag{1}
$$
事实上取 $z=X+\mathrm iY$，两根复荷按 $M=z_f/\sqrt2$ 归一使 $\langle |M|^2\rangle=1$。O(2) 旋转与总荷配平给出
$$
       1-\langle|M|^4\rangle/2=d,\qquad
       \frac{\langle\bar z_w M^{m+1}\bar M^m\rangle}
                      {(m+1)!\langle\bar z_w M\rangle}
          =\frac{\mathbb E X_w X_f^{2m+1}}{(2m+1)!!W}.
$$
用[任意分量独立荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)和[固定一荷的零点交错](../../large-charge/uniformtilt.md#保留两侧的交错)。后者的证明只用非负配平系数及逐次偏导的右半平面稳定性，不需 $N=2$。先对单点 $w$ 使用再求和，得 (1)。同样去掉 $w$ 得 $\mathbb E X_f^{2j}\le(2j-1)!!$。

## 同块的统一可积性

对 $|\mathbf g|=2m,\ 0\le g_i\le C f$，任意整数 $k\ge1$，
$$
       \boxed{\qquad
          \mathbb E^+[U_{\mathbf g}^k]
                       \le C^{2mk}(2mk+1)!! .
       \qquad}                                                       \tag{2}
$$
由同轴矩的非负性，可把每个测试放大成 $C f$。给定 $r$ 时，反复使用同块坐标乘积的非负协方差，
$$
           U_{(w,f)}(r) U_{(f^{[2m]})}(r)^k
                         \le\mathbb E[X_w X_f^{2mk+1}\mid r],
$$
其中 $f^{[j]}$ 指重复 $j$ 份。除以 $W$、取均值、使用 (1)。对另一块，$\mathbb E^+[V_{\mathbf g}^k]\le\mathbb E[V_{\mathbf g}^k]\le C^{2mk}(2mk-1)!!$，第一步是 FKG，第二步用 Jensen。没有在同块对 $L$ 自身要求任何高次矩。

## 另一块的整张条件矩表

若 $0\le g_i\le C f$，则
$$
 \boxed{\quad
    0\le\mathbb E V_{\mathbf g}-\mathbb E^+ V_{\mathbf g}
      \le C^{2m}(2m-1)!!
                         \left(m\sqrt d+\binom m2 d\right).
 \quad}                                                               \tag{3}
$$
左端由 FKG。差作为每个 $g_i$ 的函数线性，故可放大到 $C f$。给定 $r$ 的独立性和内部旋转给出
$$
         \mathbb E^+ V_{f^{[2m]}}
               =\frac{\mathbb E X_w X_f Y_f^{2m}}{W}
               =\frac{\mathbb E X_w X_f^{2m+1}}{(2m+1) W}.
$$
例如对 $X_w$ 与另外 $2m+1$ 个同窗磁腿的旋转不变矩，各种配对系数相同，只有 $X_w$ 配到 $X_f$ 时才进入第一个混合坐标的矩。用 (1) 与无外端矩上界即得 (3)。

记一组有限多个这种 $V$ 为 $\mathbf V$。对坐标 Lipschitz 常数为 $c_i$ 的实函数 $F$，
$$
      \left|\mathbb E^+F(\mathbf V)-\mathbb E F(\mathbf V)\right|
             \le \sum_i c_i(\mathbb E V_i-\mathbb E^+ V_i).
                                                                      \tag{4}
$$
因为 $\sum c_i V_i\pm F(\mathbf V)$ 都递减，分别对 $L$ 应用 FKG。由此当 $d\to0$，另一块整个有限条件矩表的分布在有无外端偏置时趋于相同，允许随图选择受同一个窗控制的测试。由 (2) 及其下一行的矩界还可处理任意固定多项式。

## 无权两表的渐近独立

若 $d\to0$，在 $\mathbb P$ 下，两块有限条件矩表 $\mathbf U,\mathbf V$ 的任一共同聚点是独立的。更定量地，对各自坐标 Lipschitz 常数 $c_i,d_j$ 的两函数 $F,G$，
$$
       |\operatorname{Cov}(F(\mathbf U),G(\mathbf V))|
            \le \sum_{i,j} c_i d_j
                           [-\operatorname{Cov}(U_i,V_j)] .         \tag{5}
$$
对 $\sum c_i U_i\pm F,\ \sum d_j V_j\pm G$ 分别配同号及异号，用 FKG 后相加。每项右侧非负且可按各腿放大到共同窗。若 $U_i,V_j$ 分别为 $2m,2n$ 阶，旋转及条件独立给
$$
       \mathbb E U_{f^{[2m]}} V_{f^{[2n]}}
       =\frac{(2m-1)!!(2n-1)!!}{(2m+2n-1)!!}
                          \mathbb E X_f^{2m+2n}.
$$
无外端零点抽样使其与各自期望乘积差为 $O_{m,n}(d)$。故 (5) 右侧趋零，紧性由高矩得到。

上述独立性只比较**不同块**的条件矩。$U_{(f,f)}$ 与 $V_{(f,f)}$ 虽由互补振幅给出，其联合极限独立并不单独推出任一块方差集中。单块的条件四点亏损尚可能与该块条件方差的波动抵消。在 $N\ge5$ 时，一份正交分解不能使两块都至多二维；(1) 仍适用，但本页没有把所需振幅正关联推广到该情形。
