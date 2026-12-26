# 非平凡对角对称在边带缩小时的相位抵消

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[全格距磁极限 W](../normalization.md#只需要哪一种唯一性)。用[物理局域网的内在识别](../cofinal/intrinsic.md)和[紧交换群](../comparison/symmetry.md#从有限表取出酉)的物理空间 $\mathcal K=\mathcal K_{\rm loc}$、真空 $\Omega$、局域量子代数 $\mathcal R(O)$、磁乘子 $\mathcal D$ 与对角对称群 $\mathcal G$。$\mathcal G$ 的元素是 $\mathcal D$ 中保持真空且保留每个开坐标矩形物理代数的酉。$\omega$ 表真空态。本页的作用是把[边带内的相位](../screening/local.md)缩到零时须排除的情形定量化。

## 结论

固定开坐标正方片 $X$ 和 $1\ne V\in\mathcal G$，记 $\alpha=\operatorname{Ad}V$。以 $X^\eta$ 表最大范数增厚。令 $v_\eta$ 为任一收缩，满足
$$
   v_\eta A=\alpha(A)v_\eta\quad(A\in\mathcal R(X)),\qquad
   [v_\eta,B]=0\quad(B\in\mathcal R(\Pi\setminus\overline{X^\eta})) .
                                                                   \tag{1}
$$
例如[局部相位 (1)](../screening/local.md#取掉远框外的相位)给出的酉符合要求。对每个常数 $b>0$，令 $C_\eta$ 为 $\partial X$ 的开 $b\eta$ 邻域。则
$$
   \boxed{\quad
     \sup_{\substack{L\in\mathcal R(C_\eta)\\ \|L\|\le1}}
          |\omega(L v_\eta)|
           \ \le\ C_{V,X,b}\sqrt{\eta\log(e/\eta)}
                               \quad(0<\eta\ll1).
         \quad}                                                     \tag{2}
$$
也可把 $L$ 放在 $v_\eta$ 右侧。并且 $v_\eta\to0$ 弱算子收敛，对满足 (1) 的收缩一致。因此若 (1) 中第二式可取 $\eta=0$，则只有零交织算子。这一断言针对有直边的几何，尚未证明单由 (1) 正余量上的酉存在便能取到非零极限。

对局部相位酉，还可将 (2) 用于其任意整数次幂 $v_\eta^k$，只要 $V^k\ne1$。特别，若 $V$ 的阶无限，给定 $C_\eta$ 内全部磁角乘子后，$v_\eta$ 的条件分布弱趋于圆周 Haar 概率，按每份连续测试的条件均值在一阶中收敛理解。允许 $\eta$ 每改变一次便更换一次实现。

## 对称与几何变换

空间平移同 $\mathcal G$ 对易，见[平行平移的证明](../comparison/symmetry.md#平行平移自动对易)。这里还需要每个正伸缩。由 W 及[标度和指数](../normalization.md#标度和指数)，可用[不动场上的物理伸缩群](../cofinal/dilate.md#不动场上的强连续性)。记将区域放大 $\lambda$ 倍的强连续酉为 $D_\lambda$。它固定真空，把 $\mathcal R(O)$ 送到 $\mathcal R(\lambda O)$，把有界支撑的磁乘子送到相应的伸缩乘子，因此正规化 $\mathcal G$。$\mathcal G$ 的共同本征向量张成稠密空间。每个这样的向量经 $D_\lambda$ 作用仍是本征向量，且 $\lambda$ 充分近一时同原向量内积非零。不同特征标的向量正交，故其特征标未变。对每个向量分别把任意 $\lambda$ 分为足够多次同一近一参数的伸缩，即得
$$
                           D_\lambda V=V D_\lambda
                              \quad(V\in\mathcal G).                 \tag{3}
$$
因此正文仅要求所选磁聚点在所有尺度变换下不动。

另有两点不需 W。空间旋转同样正规化 $\mathcal G$，用[旋转协变 (1)](../cofinal/rotate.md#物理旋转搬动局部平方根投影和量子网)和任意小片生成即可。由强连续性及不同特征标的正交性，它也同 $\mathcal G$ 对易。对坐标反射 $R$，由[楔的模共轭 (1)](../cofinal/mirror.md#物理轴楔的模共轭就是真面反射)，$J=K R$，其中 $K$ 是真面复共轭。$V$ 保持楔与真空，故同 $J$ 及楔模群对易；又 $KVK=V^*$，所以 $RVR^*=V^*$。这里楔由相应的面上开半面代数给出，见[从时间零恢复物理演化](../cofinal/intrinsic.md#从时间零恢复物理演化)。同处的模推进与空间平移关系还给出 $V$ 同实时间平移对易。

## 在一直边的两侧选测试

固定 $X$ 的一条直边。先把这条直边延成整条直线，在两侧任取相离的两只有界开方片，记为 $U,W_0$，其中 $U$ 在内侧，均与直线留正距。存在自伴收缩
$$
            A\in\mathcal R(U),\qquad B\in\mathcal R(W_0)
$$
使
$$
                  c=\omega(BA),\qquad d=\omega(B\alpha(A)),
                       \qquad |c-d|>0 .                            \tag{4}
$$
否则取复线性张成，$B^*\Omega$ 稠密给 $\alpha(A)\Omega=A\Omega$，而 $A\Omega$ 也稠密，由 $V\Omega=\Omega$ 有 $V=1$。两次稠密均由[任一小开盒的物理循环](../cofinal/generate.md#任一小开盒内的物理循环)。

选定直边中间的一段定长闭子段。向两侧以 $r=C_b\eta$ 为比例同时缩放上述几何并沿直边平移，使内窗严格含在 $X$ 内，外窗在 $\overline{X^\eta}$ 外，二者均与 $C_\eta$ 正离。$C_b$ 可依赖固定测试几何，取得足够大。沿这段以步长 $L_0r$ 排列 $N\asymp 1/r$ 组，$L_0$ 足够大。每组的两窗都在半径 $C_0r$ 的一只小方片内，各大一倍的方片仍两两正离。各组算子写成
$$
         P_i=B_i A_i,\qquad Q_i=B_i\alpha(A_i),\qquad 1\le i\le N .
$$
由 (3) 及空间平移对易性，各自的真空均值恰为 $c,d$。注意每个 $P_i,Q_i$ 都是自伴收缩。不同组间可以一起使用[平面量子最大相关 (1)](../../ising-ii/maximal.md#结论)，得到
$$
        |\omega(P_iP_j)-c^2|+|\omega(Q_iQ_j)-d^2|
                        \le C/(1+|i-j|).
$$
为将该式从真格传到物理网，可以先用固定两只略大方片及[同一局部代数的有界实现](../modular/duality.md#收缩和放大)。在物理空间上的酉如有正规商，先在中央支撑上提升，再在另一角加恒等。对自伴收缩按一个酉的实部表示，只须在真空上同时强实现酉和伴随，即保持两个收缩的配对。每次先固定 $\eta$，故没有把随 $n$ 增长的测试数放进超滤。也可在每枚稍大方片上先取生成代数的有界强星逼近。

记两列的算术平均为 $P,Q$，由上式有
$$
             \|(P-c)\Omega\|+\|(Q-d)\Omega\|
                          \le C\sqrt{\log(eN)/N}.                   \tag{5}
$$
由 (1)，$v_\eta P=Qv_\eta$。因此对任意收缩 $L$，只要与所有 $Q_i$ 对易，就有
$$
 \begin{aligned}
       (c-d)\omega(Lv_\eta)
               &=\omega(Lv_\eta(c-P))+\omega((Q-d)Lv_\eta),\\
       |c-d|\,|\omega(Lv_\eta)|
               &\le \|(P-c)\Omega\|+\|(Q-d)\Omega\|.
 \end{aligned}
$$
这比 (2) 的支撑要求略弱。$L$ 放在右侧时只需与所有 $P_i$ 对易。结合 (4)、(5) 得到 (2)。

对任一固定的两枚局部制备 $D_1,D_2$，若都支在一只与这条闭子段正离的小开方片内，$\omega(D_1^* v_\eta D_2)$ 同样有 (2) 的上界乘 $\|D_1\|\|D_2\|$。事实上 $D_1,D_2$ 均与 $P,Q$ 对易，对上式分别在左右多放这两槽即可。由该小方片的真空循环及 $\|v_\eta\|\le1$，得弱算子结论。

## 磁乘子的条件均值

若 $v_\eta$ 为[任意正余量内的磁酉](../screening/local.md#取掉远框外的相位)，且 $V^k\ne1$，则 $v_\eta^k$ 仍满足相应的 (1)。负幂用 $\alpha(\mathcal R(X))=\mathcal R(X)$。在 (2) 中取 $L$ 为 $C_\eta$ 内任意磁乘子收缩。磁空间上由真空实现的普通乘法即给
$$
    \left\|E_\omega[v_\eta^k\mid\mathcal D(C_\eta)]\right\|_1
                    \le C_{V,k,X,b}\sqrt{\eta\log(e/\eta)} .         \tag{6}
$$
若 $V$ 阶无限，(6) 对每个非零整数都成立，由三角多项式的一致逼近得到开头的条件分布结论。若阶为 $m>1$，可对给定边带中的 $m$ 次幂作如下归一化。$v_\eta^m$ 与 $\mathcal R(X)$ 对易，按[边带比值 (2)](../screening/local.md#两份局部实现只在边带相差)对恒等作用取两份实现 $v_\eta^m,1$，得 $v_\eta^m\in\mathcal D(C_\eta)$，此处取 $b>2$。将原 $v_\eta$ 乘 $(v_\eta^m)^{-1/m}$ 的一份可测分支，所得酉取值于 $m$ 次单位根。该乘子与内方片代数仍对易，因为只由 $v_\eta^m$ 作函数演算得到。式 (6) 对 $1\le k<m$ 不变，由有限 Fourier 反演得到条件分布到均匀律的平均总变差亦为 $O_{V,X,b}(\sqrt{\eta\log(e/\eta)})$。

这些估计排除相位在物理弱拓扑中有非零极限的可能。它们尚不能排除越来越窄的边带中出现上述条件均匀性。
