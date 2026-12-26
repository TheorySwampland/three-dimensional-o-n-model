# 阶梯球面的真高斯接缝与径向磁腿

**原格恒等式与条件极限，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta=\beta_\chi$。取半径 $R\to\infty$ 的格距列，磁场以 $s_x/b_R$ 为点单位，
$$
       b_R^2\asymp R^{-3}X_R,\qquad
       X_r=\sum_{Q_r}\mathbb E(s_0\cdot s_x).
$$
假设磁场收敛，且有
$$
         X_\ell/X_R\lesssim(\ell/R)^{3-p}
                   \qquad(1\le\ell\le R),\qquad 1<p<2 .             \tag{1}
$$
允许单独选列。[超一次全历史与非高斯纪录](../virial/record.md)已给相应的原格列。本页的极限公式不要求伸缩律。其后的闭性判据另加指定阶的伸缩。

## 过球键与两侧势

取格点集 $|x-z|<R$，球心 $z\in[0,1)^3$。每条过球边 $e=(x,y)$ 从内定向到外，记
$$
  a_e=y-x,\qquad m_e=(x+y)/2-z,\qquad n_e=m_e/|m_e|,\qquad
       \alpha_e=n_e\cdot a_e>0,\qquad k_e=|n_e|_1\in[1,\sqrt3].
$$
取任意固定实数 $d$，对每边令
$$
    u_e(t)=\sqrt\beta\exp(-d\alpha_e/(2R)-k_e t),\qquad
    v_e(t)=\beta/u_e(t),\qquad
            W_e(t)=u_e(t)s_x+v_e(t)s_y+G_e ,
$$
其中 $G_e$ 是相互独立且与自旋无关的标准二维高斯。下文没有时间参数时均在 $t=0$ 取值。

删去过球边，在两侧各自的自由图上取
$$
       A_t(w)=\mathbb E_{\rm 内}\exp\sum_e u_e(t)w_e\cdot s_x,\qquad
       B_t(w)=\mathbb E_{\rm 外}\exp\sum_e v_e(t)w_e\cdot s_y,\qquad
                         \psi_t=\log(B_t/A_t).
$$
只有有限条过球边。可先于有限自由盒中计算，再用[自由耗尽](../../infrared/scale.md#自由态与两个方向的反射)固定 $R$ 过极限。给定 $W(t)$ 后两侧独立，因高斯平方里的跨项恰消去边能量。特别有
$$
     \nabla_e\psi_t(W)=\mathbb E[v_e(t)s_y-u_e(t)s_x\mid W(t)=W],
          \qquad
     \mathbb E[\dot W_e(t)\mid W(t)]
                                  = k_e\nabla_e\psi_t(W(t)).        \tag{2}
$$
这里 $W(t)$ 的密度正比于 $e^{-|w|^2/2}A_t(w)B_t(w)$。故在全部接缝坐标上，移动的条件速度确是对角正度量下的梯度。真实自旋一直服从原模型。与[整层的高斯分隔](../locality/gaussian.md)相比，球面只有有限个辅助变量。

对球面上的光滑双窗 $f$，取
$$
       Q_f(w)=\frac{1}{2R^2 b_R\sqrt\beta}
                        \sum_e \frac{f(n_e)}{k_e}\cdot w_e,\qquad
       D_f(W)=2R\sum_e k_e\,\nabla_e Q_f\cdot\nabla_e\psi_0(W).
$$
作为随机变量时 $Q_f$ 取在 $W=W(0)$。当 $D_f$ 只插一枚并且余下全是接缝读数，允许由 (2) 换成
$$
    \widetilde D_f=
        \frac1{R b_R}\sum_{e=(x,y)} f(n_e)\cdot
          \left[e^{d\alpha_e/(2R)}s_y-e^{-d\alpha_e/(2R)}s_x\right]. \tag{3}
$$
包括一枚这样的腿与其它读数的任意联合累积量。于是对 $Q_{f_i}(W(t))$ 的联合累积量求 $2R\partial_t|_0$，恰为各腿依次换成 $D_{f_i}$ 后求和。

## 不同阶的极限

以 $C_n$ 记极限场的分离 $n$ 点连通核，按各窗的实分量收缩。积分用球面面积。对任一固定 $n\ge4$，
$$
 \boxed{\quad
      \lim_R\operatorname{cum}(D_{f_1},Q_{f_2},\ldots,Q_{f_n})
       =\int_{(S^2)^n}
             (\omega_1\cdot\partial_1+d) C_n(\omega_1,\ldots,\omega_n)
                            \prod_i f_i(\omega_i)\,dS_i .
       \quad}                                                       \tag{4}
$$
球心可以任意选取，**包括各窗重叠**。$n=2$ 时若两窗互离也一样。一般两窗时在左边先对球心 $z\in[0,1)^3$ 均匀平均，(4) 仍成立。奇数阶恒零。没有速度的整组 $Q_f$ 一律收敛到通常的球面磁迹，含全矩收敛。

先看测度和分离部分。对每个单位坐标向量或其反号 $a$，
$$
   R^{-2}\sum_{e:a_e=a}\delta_{n_e}
                       \ \longrightarrow\ (\omega\cdot a)_+\,dS .
$$
沿与 $a$ 平行的格线逐条计数，在投影单位圆盘上是普通 Riemann 和，圆周附近先作截断，常数对 $z$ 一致。半径 $r$ 的角帽中格边数至多 $C(1+Rr)^2$，由每条这样的线至多贡献一条指定方向的过球边及帽投影的直径即知。对 $Q_f$ 求和，$\sum_a(\omega\cdot a)_+=|\omega|_1$ 恰消去 $k_e$。对 (3) 中的差分与一次权重，分别用
$$
       \sum_a(\omega\cdot a)_+ a=\omega,\qquad
                    \sum_a(\omega\cdot a)_+^2=1 .
$$
因此[分离差商收敛](../../ward/flux/chart.md#结论)给出 (4) 的分离部分。$Q_f$ 的独立高斯方差是 $O(R^{-2} b_R^{-2})=O(R^{p-2})$，趋零。由 (1) 和[两尺度点界](../../infrared/scale.md#结论与临界点)，所有普通分量二点除以 $b_R^2$ 后受
$$
                         C\left(\frac{1+|x-y|}R\right)^{-p}          \tag{5}
$$
控制。角帽上盖和 $p<2$ 允许按配对积分，去掉无差商的全部接触区。通常球面迹可先取光滑逼近再用同一可积上盖。

## 连通量多出的一条边

取原格 $n\ge4$ 的连通量 $\mathcal C_n$，已除 $b_R^n$。设 $r_{ij}=(1+|x_i-x_j|)/R$，选一对最小距离标签 $u,v$，$r=r_{uv}$。则
$$
  |\mathcal C_n|\le C_n'\!\sum_{\pi:\,uv\notin\pi}
                              \prod_{ij\in\pi}r_{ij}^{-p}=:\mathcal B .
                                                                    \tag{6}
$$
这里 $\pi$ 为完美配对。将 $u,v$ 一组与所有其余标签改成独立，连通量为零。在连通量的分拆式中，对每个乘积逐项替换普通矩，出现的差由[跨组配对](../../os/cluster.md#结论)上盖。两枚腿要么在不同块，要么同时与其它标签配对，故不含 $uv$。该证明同样给出 (6) 在所有点各移动 $c Rr$ 范围的同阶上盖，不要求这对标签保持最小。

对任意一腿的单步格差分还有
$$
               R|\nabla\mathcal C_n|\le
                       C_n'' r^{-1}(1+|\log r|)^2\mathcal B .        \tag{7}
$$
具体用[分离插值图](../../ward/flux/chart.md#结论)，对连通量的各块乘积在 $c Rr$ 长度的整段、相应复盘上有多项式逼近，复盘上界至多 $C r^{-np/2}$，格点误差至多这一量乘 $e^{-c' Rr}$。取 $k=\lceil C_n'''(1+|\log r|)\rceil$。若 $Rr\lesssim k^2$，(6) 已足够。否则在固定较小盘用前 $k$ 项 Taylor 多项式，余项的一步差至多 $C r^{-np/2} 2^{-k}/(Rr)$，原始格点误差也可吸收到 $C\mathcal B/(Rr)$。这里 $\mathcal B$ 有正常数下界，因全体距离有上界。对低次多项式先用实区间 Markov 不等式和整数网格把实段范数压到格点范数两倍，再用一次同一不等式得 (7)。

关键在于 (7) 每项的图是完美配对再多一条不同的边 $uv$，所以是森林。每条边的奇性幂都严格小于二，包括 $r^{-1}(1+|\log r|)^2$。用过球边中点的角距离加 $R^{-1}$ 替代 $r_{ij}$ 只付常数。按叶节点积分，角帽上盖使各项一致可积。特别是最短边小于 $\delta$ 的部分一致趋零，因为可在最后单独积这条边。含独立高斯及自旋的连通量至多留全自旋项，(3) 的一次权重没有差分奇性。由此完成 (4) 对 $n\ge4$ 的证明。

## 二点的中心平均

以下处理 (3) 中的裸差分。指数权的其余项用 (5) 即可。固定两条边方向 $a,b$，按两边中点相对位移 $h$ 分组。每个 $h$ 属一个平移格，$-h$ 仍属同一表。点差分与另一边两端平均的二点组合为
$$
     K(h)=\tfrac12\sum_{\sigma=\pm1}
          \big[G(h+\sigma b/2-a/2)-G(h+\sigma b/2+a/2)\big]/b_R^2 ,
$$
$G$ 为单分量二点。$K(-h)=-K(h)$，且
$$
          |K(h)|\lesssim (1+|h|)^{-1}
                          \big((1+|h|)/R\big)^{-p}                  \tag{8}
$$
由[一阶格差界](../../ward/flux/chart.md#结论)及 (5) 得到。左右两端的指数权换成一所生的误差已无 $R$ 倍，仍由普通配对处理。

把首边中点求和与球心平均合并，成为 $\mathbb R^3$ 上平移积分。令两条边的中点分别为 $v-h/2,v+h/2$，$J(h)$ 为它们同时过球的指示乘 $f_1(n_e) f_2(n_{e'})/k_{e'}$ 对 $v$ 的积分，逐分量理解。对 $|h|\le R/4$，
$$
                              |J(h)-J(-h)|\le C R .                 \tag{9}
$$
事实上置 $v=l\omega$，
$$
           A=\frac{l^2+|h|^2/4+1/4-R^2}{2R},
        \qquad B=\frac{l\,\omega\cdot h}{2R}.
$$
两条有向过球条件在零测边界外正是
$$
       |A-B|\le (v-h/2)\cdot a/(2R),\qquad
       |A+B|\le (v+h/2)\cdot b/(2R).
$$
可能贡献时 $l\asymp R$，$|A|\le C$，$|\omega\cdot h|\le C$。将 $l$ 换成 $l_0=(R^2-|h|^2/4-1/4)^{1/2}$，只在 $A$ 本身保留原变量。$d^3v=R l\,dA\,dS$。将 Jacobian 换成 $R l_0$，角窗权换成 $\omega$ 处的数值，两条右端换成 $l_0\omega\cdot a/(2R),l_0\omega\cdot b/(2R)$，$B$ 换成 $l_0\omega\cdot h/(2R)$。对每一方向，两个区间的长度误差、权重误差及 Jacobian 的相对误差至多 $C(1+|h|)/R$，负半宽的区间解释为空。方向带面积至多 $C/(1+|h|)$，故总误差至多 $C R$。主项是两区间交长，对 $B$ 变号不变，得 (9)。

在 $1+|h|\asymp l\le\delta R$ 上，结合 (8)、(9) 和两窗单位，费用至多
$$
           C R^{-3}l^3 R\,l^{-1}(l/R)^{-p}
                                =C(l/R)^{2-p}.
$$
以二幂求和后随 $\delta\downarrow0$ 消失。分离处仍用原差商收敛，完成二点式。此处仅为接触项使用格胞平均，未将连续球面上的法向差商作绝对可积假设。

## 伸缩场上的梯度问题

若另有至四阶的伸缩律，磁维数为 $d$，则式 (4) 定出的四次响应
$$
               \mathcal J_R(f)[g]=\operatorname{cum}
                              (D_g,Q_f,Q_f,Q_f)
$$
在任一固定有限维球面窗空间上系数收敛。记极限为 $\mathcal J$。令 $g=f$，四枚腿给相同值，由共同伸缩的导数得
$$
                              \mathcal J(f)[f]=0.                   \tag{10}
$$
若 $\mathcal J$ 是闭的一形式，即对任意固定球面窗 $f,g,h$ 有
$$
 \boxed{\quad
      \partial_h\mathcal J_R(f)[g]
          -\partial_g\mathcal J_R(f)[h]\longrightarrow0 ,
          \quad}                                                   \tag{11}
$$
则 $\mathcal J=0$。确实由三次齐次及闭性，
$4\mathcal J(f)[g]=\partial_g(\mathcal J(f)[f])$。极化后得球面上每枚根的径向式。二点纯幂已经逐根满足同一式，加回配对得到普通四点式。由[四点外接球](../mirror/radial.md#四点时的另一种单侧)，这给完整四点共形。反向若已有四点共形，由反演固定球面、沿法向微分反号，逐根径向式也成立，故 (11) 是充要条件。条件只须在互离四片的极化系数上检验，因为分离式可逐点读出。

(2) 的微观梯度是严格恒等式，(11) 要求的是取与宏观读数的混合累积量后仍有闭性。条件平均与参数微分未被交换，两者之间仍缺一项控制。对于 $n>4$，同样的闭性给球面一根径向式，单用外接球不再覆盖一般构形。
