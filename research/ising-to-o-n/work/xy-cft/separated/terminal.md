# 删去一条双副本开迹的有向二点行增量

**有限图推导，待复核。** 用[任意背景双副本](erasure.md)的正振幅 $p$、中性整数荷 $P$、$R_A,K$ 和四腿缺损
$$
          W_{az;bf}
             =K_{ab}K_{zf}+K_{af}K_{zb}
                 -p_a p_z p_b\sum_j p_j f_j R_{a+z-b-j}.
$$
点腿可按任意确定实表分别求和。抽取从 $a$ 到 $b$ 的 $\alpha$ 开迹，按 $K_{ab}$ 归一成概率，整条开迹连同末次停留都删掉。记新半径及背景为 $p',P'$，新核为 $K'$。即 $p_i'^2=p_i^2-T_i$，$P'=P+\tfrac12(a-b-D_\eta)$。

## 精确均值和平方

任意 $a,b,z$ 与实表 $f$ 都有
$$
 \boxed{\begin{aligned}
      K_{ab} E_{ab}(K_{zf}-K'_{zf})
           &= \tfrac12 W_{az;bf},\\[2mm]
      K_{ab} E_{ab}\left[
          (K'_{zf}-K_{zf})^2
            +\frac{T_z}{(p_z')^2}(K'_{zf})^2\right]
           &=\tfrac12 K_{zb}\,W_{az;ff}.
 \end{aligned}}                                                     \tag{1}
$$
这里方向是 $K_{zb}$，不作对称化。取 $a=b$ 时第二式即[删圈中的行二次变差](erasure.md#同一行的二次变差由-wick-缺损控制)。取 $b$ 为非零非负表时，只需混合开迹后按总质量归一，(1) 仍成立。

第一式的路径切换与[前缀终止](prefix.md#允许碰到两根外腿)相同。具体地，写 $f$ 为点 $j$，物理源 $P+a-b,-P+j-z$ 中保留 $\alpha$ 连接 $a\to b,j\to z$。先读第一条，剩下 $K'_{zj}$，所以这部分质量是 $K_{ab}E_{ab}K'_{zj}$。交换配对 $a\to z,j\to b$ 中把第二条反向，得到源 $P+a-j,-P+b-z$ 中的 $a\to z,b\to j$。两处交换量相等，去掉它们以后，把每处保留的第二条路反向，正好尽遍 $P+a+z-b-j,-P$ 的两种连接。故每处交换量为 $W_{az;bj}/2$。全部计算都保留外振幅，未指定标签重合时仍按编号计数。

记 $H_{az;bf}=K_{ab}K_{zf}+K_{af}K_{zb}-W_{az;bf}$。第二式只需另证
$$
  K_{ab} E_{ab}\frac{p_z^2}{(p'_z)^2}(K'_{zf})^2
          = K_{zf} H_{az;bf}-\tfrac12 K_{zb} H_{az;ff}.             \tag{2}
$$
在两份源
$$
              P+a+z-b-j,\qquad -P+l-z
$$
上乘振幅 $p_a p_b p_z^2 p_j p_l$ 及测试 $f_j f_l$，对 $j,l$ 求和；总和是 (2) 右边的首项。$\alpha$ 仅在 $a,l$ 有正标签、$b,j$ 有负标签。若连接 $a\to b,l\to j$，先删第一条，余荷变为
$P'+z-j,-P'+l-z$。两枚 $z$ 的振幅是原图外部因子，$\alpha$ 没有这两个端头，因而保持 $p_z^2$；$j,l$ 的外振幅改成 $p'_j p'_l$。这正是 (2) 左边。

若连接 $a\to j,l\to b$，反向第二条，物理源变为
$$
               P+a+z-j-l,\qquad -P+b-z .
$$
$\alpha$ 带 $a,b$ 两枚正腿，负腿 $j,l$ 的测试相同。指定 $a$ 接 $j$ 占总量的一半，正是 (2) 右边扣掉的项。由此证得 (2)。任意重合按标签逐项处理，配对阶乘分母与边权在反向过程中均不变。将 (2) 及第一式代入平方，含 $H_{az;bf}$ 的项恰好抵消。由 $p_z^2-(p_z')^2=T_z$ 得 (1)。

## 在开迹前缀上的应用

按[前缀](prefix.md)的步数读数，终时为 $\tau_*$。任意 $b,f\ge0$，$K_{ab}>0$，令
$$
     L_\tau=K_{zf}(\tau),\qquad
     e_z=\frac{K_{zb} W_{az;ff}}{2K_{ab}},\qquad
                d_z=\frac{W_{az;bf}}{2K_{ab}} .
$$
$K,W$ 的无时刻项均在初态计算。则
$$
 \begin{aligned}
     &0\le d_z\le\sqrt{e_z},\\
     &\Pr_{ab}\!\left(\sup_{\tau\le \tau_*}
                |L_\tau-L_0|>h\right)
                  \le 4 e_z/h^2 + 2d_z/h \qquad (h>0),\\
     &E_{ab}|L_\tau-L_0|\le\sqrt{e_z}+d_z .
 \end{aligned}                                                       \tag{3}
$$
确实 $L_\tau$ 是非负上鞅。在每一时刻把它写成
$E_{ab}[L_{\tau_*}\mid\mathcal F_\tau]$ 加非负上鞅，后一项初值为 $d_z$。前一项与 $L_0$ 的差以 (1) 用平方最大不等式，后一项用一阶最大不等式。$L_\tau$ 的上升尖峰仍可能集中在被选读的少数位置，(3) 没有声称最大值的二阶界。


## 一个无条件的有限窗估计

任取点集 $D$，$n=|D|$，$X>0$，初态 $p=1,P=0$。初始四点缺损和行和满足
$$
     \Delta=\frac1{n^2 X^2}\sum_{a,z,b,j\in D} W_{az;bj},
              \qquad \max_{z\in D}\sum_{i\in D} G_{zi}\le B X .
$$
取 $D$ 上任意 $0\le u,h\le1$ 和 $|f|\le1$，以有限测度
$\mu=\frac1{nX}\sum_{a,b\in D}u_a h_b M_{ab}$
开一条迹。写 $k'=K'/X$，$g=G/X$，只限于 $D\times D$。则
$$
   \boxed{\quad
     \int\frac1n\sum_{z\in D}
        \left[
          |[(k'-g)f](z)|^2+
             \frac{T_z}{1-T_z}|(k'f)(z)|^2\right]\,d\mu
                    \le \tfrac B2\,\Delta .
      \quad}                                                        \tag{4}
$$
由 (1) 左边即
$(2 n^2 X^3)^{-1}\sum_z G_{zh} W_{uz;ff}$，给出 (4)。因此对任意 $0\le A\le1$，包括依据整条轨迹、各步时间和另一种方向所作的筛选，
$$
        \int A\, n^{-1}
                    |\langle d,(k'-g)f\rangle|\,d\mu
             \le (B\Delta/2)^{1/2}\left(\int A\,d\mu\right)^{1/2}
             \qquad(|d|\le1).
$$
当 $f\ge0$ 时，按 (3) 先固定起点或直接使用混合终点，再对 $z$ 求和，有
$$
       \frac1n\sum_z \mu\left\{
          \sup_{\tau\le\tau_*}|[(k(\tau)-g)f](z)|>s\right\}
                   \le 2B\Delta/s^2+\Delta/s .                    \tag{5}
$$
这里 $k(\tau)=K(\tau)/X$。有号测试拆成正负两项。这些界的右边不含任何二点平方和。单取指示窗的四阶 Wick 缺损趋零，便能在开迹全程对预定测试使用 (5)。
