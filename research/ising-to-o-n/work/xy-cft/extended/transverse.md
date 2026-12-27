# 非磁距离与横向速度在同一张实际表上的估计

**研究推导，待复核。** 取[连续定标](moving.md)及[应力与速度的直接读法](stress.md)。在同一个不动聚点 $P$ 处固定有穷上端 $L\ge3$，保留至此上端的全部物理能层。下述分解始终用 $P$ 的点标签，即使真实格长处的磁律尚未不动。

## 点表与非磁距离

给定有限互离位置 $x_i$、有限能量 $d_i\le L$，读
$$
         Z_t(\mathbf x)(f_1,\ldots,f_k)
                 = E_p\prod_i \tau^*_{e^t x_i}W_{d_i}(t) f_i .
$$
$\tau^*$ 用逐轴线性插值。一枚位置允许固定为零，其余可以对位置积分。用物理紧交换群 $G=G_P$ 在每个槽的标签上同时作用，对 $G$ 的平均记作 $\Pi$。等价地，在各荷基上只保留积荷为一的分量。$P$ 的点表 $Z_P$ 是中性的，即 $\Pi Z_P=Z_P$。真格表不预设这一点。以 $P_{\rm m},P_{\rm x}$ 分别表 $S$ 的磁部分和正交余部，后者包括所有非磁三次激发。对 $V_d$ 上的矩阵以 $B^{\rm off}$ 表 $\sum_{\chi\ne\psi}Q_\chi B Q_\psi$。

取一批固定有限检验，包括[连续定标 (4)](moving.md#每个时刻的同一组归一)、[应力读数 (5)–(6)](stress.md#两次线性求解)、[低层外行 (5)](moving.md#移动标记的一组固定外行)及下文用到的点表。每一项可收下支撑在同一互离紧集的整张连续数表，取各槽的 Hilbert 张量范数及位置上确界，再在有限项之间取最大。记
$$
                      \delta(t)=\|(1-\Pi) Z_t\|.
$$
这是一份到中性子空间的距离。不是到真实不动场族的距离。任意固定的更大表只要控制这些有限检验，也可用于所有右侧上盖。

## 有限表中的全纯函数

在 $Z_P$ 的统一小复球中有全纯函数 $\mathfrak B_d,\mathfrak M_d$，以及[整枚速度](stress.md#结论)的 $\mathfrak v$，使
$$
 \begin{aligned}
     \mathfrak B_d(Z_t)&=M_d(t)+A_d(t),&
         \mathfrak M_d(Z_t)&=M_d(t)+O(\omega(t)),\\
     \mathfrak v(Z_t)&=v(t)+O(\omega(t)),&
          v'(t)&=-\mathfrak B_3(Z_t)|_S v(t)+O(\omega(t)).
 \end{aligned}                                                       \tag{1}
$$
首项及末项按几乎处处成立。对任何上述球中的中性表 $Z$，
$$
          \mathfrak B_d(Z)^{\rm off}
              =\mathfrak M_d(Z)^{\rm off}=0,\qquad
                         P_{\rm x}\mathfrak v(Z)=0.                \tag{2}
$$
特别地有
$$
 \boxed{\begin{aligned}
   \|P_{\rm x}v(t)\|+\|M_d(t)^{\rm off}\|+\|A_d(t)^{\rm off}\|
            &\le C(\delta(t)+\omega(t)),\\
     \|P_{\rm x} v'(t)+P_{\rm x}\mathfrak B_3(Z_t)P_{\rm x} v(t)\|
            &\le C(a(t)\delta(t)+\omega(t)).
 \end{aligned}}                                                      \tag{3}
$$
由于 $\mathfrak B_3(Z_P)=0$，第一项还给 $\|P_{\rm x}v'\|\le o(1)\delta+O(\omega)$。这些结论不需要先证明[一枚非磁槽的检测](coordinate.md#磁与非磁的一次坐标可以分开定标)。尤其不把到 $S_{\rm act}$ 的定性小量当成二阶误差。

### 对定标方程求导

若 $g$ 为互离紧集内的固定光滑权，记 $Z(g)=\int g(\mathbf x) Z(\mathbf x)d\mathbf x$。有一份点表的精确微分公式
$$
  \partial_t Z_t(g)=\mathfrak R_g(Z_t),\quad
  \mathfrak R_g(Z)=Z\!\left(\sum_i d_i g-
                \sum_{x_i\ {\rm 积分}} \operatorname{div}_{x_i}(x_i g)\right)
                +\sum_i Z(g)[\mathfrak B_{d_i}(Z)]_i .              \tag{4}
$$
$[\,]_i$ 表在第 $i$ 个槽代入矩阵。这里暂按 $\mathfrak B_d=M_d+A_d$。确实整格位置插值是固定原格读数关于 $e^t x$ 的分段多线性函数，中心导数精确等于 $x\cdot\nabla_x$，在积分内直接分部。位置固定为零时该导数为零。原读数的导数由[连续表 (1)](moving.md#结论)给出。有限格读数的全部局部参数积分可先在固定时间紧段计算，不需要随格长一致的逐点二阶矩。

将 (4) 用于首层归一方程及每层 (4) 的固定检验。首层仅一实数，余下的每层为一组系数属于 $\operatorname{End}_\Gamma(V_d)$ 的线性方程，磁腿的系数此前已经确定。由[有限检验的左逆 (3)](moving.md#两端为任意能量的有限组磁检验)，主矩阵在基点可逆。故可在小复球用 (4) 的零导数条件依次解出所有 $\mathfrak B_d$，得 (1) 首项。对 $Z_P$，物理伸缩使空矩阵 $\mathfrak B_d=0$ 满足这些方程，故这是所取值。

对中性表，取时间反射的标签为左槽。每个 $Q_\chi$ 的反射标签在 $Q_{\bar\chi}$，因为 $\vartheta=\Theta J_1$，复共轭保持各荷，模共轭取共轭荷。故各检验的真实矩阵及加空间散度后的矩阵都为荷对角。将待求矩阵作用到一侧时，反射放在标签变换之后，取转置仍保持对角和非对角块的分解。所用的左逆 $\Pi_d$ 也是按这两部分选的。故 (2) 中 $\mathfrak B_d$ 的结论成立。这里用 $\Theta$ 实基作复线性延拓，转置不对独立变量作共轭。

### 读出 $M_d$ 及速度

在[伸缩矩阵的指定读法 (6)](moving.md#移动标记的一组固定外行)中，把真实 $T$ 换成[表内应力系数 (3)](stress.md#结论)乘相应的两份 $W_3$ 标号，再将格和改为积分。误差 $O(\omega)$ 来自壳上正距各小壁的 (1)，以及固定位置一格移动的 $O(1/R)$，按切盒即够。故只须固定二、三点及小矩阵逆，给出 $\mathfrak M_d$。两份应力标签及首层磁点都在磁空间，故 $\mathfrak t$ 只读积荷平凡的槽。对中性表，外行和伸缩矩阵的两个槽仍按上节时间反射的规则只读同一荷。$\Gamma$ 置换荷投影，故平均后仍为荷对角。矩阵逆和各层限制保持这一点。$\mathfrak v$ 的读法用[梯度配对 (6)](stress.md#两次线性求解)，中性表上左边对非磁 $f$ 为零，右边系数矩阵在 $S_{\rm mag},S_{\rm ex}$ 间无混合，一致可逆。得 (2)。在小球内比较 $Z_t,\Pi Z_t$，全纯局部 Lipschitz 界给 (3)。

## 横向的一次导数

对于任意指定有限批上述光滑权，可将它们及其散度所需的点表都放在同一份 $\delta$ 中。则
$$
 \boxed{\begin{aligned}
    (1-\Pi)\partial_t Z_t(g)
       &=(1-\Pi)D\mathfrak R_g(\Pi Z_t)[(1-\Pi)Z_t]+O_g(\delta^2),\\
    \|(1-\Pi)\partial_t Z_t(g)\|&\le C_g \min(\delta,a),\\
    \|\mathfrak B_d(Z_t)^{\rm off}\|
       +\|P_{\rm x}D\mathfrak v(\Pi Z_t)[(1-\Pi)Z_t]-P_{\rm x}v\|
       &\le C(\delta+\omega).
 \end{aligned}}                                                      \tag{5}
$$
其中末行第二项单独有 $C(\delta^2+\omega)$ 的上盖。确实 (4) 在中性表上仍中性，故第一行由 Taylor 式。真实表在任一固定正距上有 $O(a)$ 的时间导数上盖，直接用[连续定标的磁探针论证](moving.md#每个时刻的同一组归一)对每个槽作同样的平移和伸缩，不需要有磁腿。于是第二行也成立。末式用 (1)–(2) 的 Taylor 展开。特别真实非磁距离有
$$
            |\delta(t)-\delta(s)|\le C\int_s^t a(x)\,dx\qquad(s\le t)
$$
在选定邻域的深处成立，因为这些点表在固定互离紧集上逐坐标绝对连续且导数有共同上盖。

(4) 是在平滑测试上对格长导数的全纯表达，它单独还没有给出全表导数对速度的一次因子。为把这个因子取到二阶余量，需要在移动壳上消去全部有限带以下的接触。
