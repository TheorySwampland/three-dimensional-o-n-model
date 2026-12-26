# 擦掉的环与余图平面环的交换

研究推导，待复核。有限零场球面图，整数 $N\ge2$，$\alpha=N/2$。本页在[擦圈后的访问集合](../inequality/erase.md)之外保留所有有向净数。固定一条自避骨架后，擦掉的步恰与余图一个平面中碰过骨架的步可交换。用此给出三维最近邻整个候选温区内，**每一步骨架的额外净流热读数在 $1/100$ 与一之间**。余图读数相对原真空的变化仍未定号。

## 条件于自避骨架

在 $G_{xy}=\langle s_x\cdot s_y\rangle>0$ 中按[无色点积权 (2)](circulation.md#一条迹与余图)抽出一条完整有向迹 $\eta$。从起点依时间顺序擦圈，得自避路 $\gamma$，顶点集 $D$。给边选择定向，$b(\gamma)$ 为骨架有向净数，$W$ 为被擦去各段的有向净数之和。给定 $\eta$，余图指每点在 $N+2m_i(\eta)$ 维单位球面上只用前 $N$ 个坐标参与原相互作用的无源模型，$m_i$ 含起终点访问。取其中一个内平面的无源净流 $n$。余图在选定平面的圆周指数展开中可保留相反箭头，记 $k_e$ 为这两向箭头的总数。$v_e$ 为被擦各段在边 $e$ 的总通过数。

以下条件律都在固定骨架 $\gamma$ 后计算。联合律 $(W,v,n,k)$ 只依赖 $D$，可按下列方法生成。

* 先抽一批有独立身份的闭游走，每条保留双向中的一个走向。给定不定向游走，非自反的两种方向独立等概率，自反者的净数为零。
* 给定游走，逐条独立分到下表三列，概率正比于表中数字。

|闭游走|不计|余图平面|擦去部分|
|---|---:|---:|---:|
|经过 $D$|$\alpha-1$|$1$|$1$|
|避开 $D$|$\alpha-1$|$1$|$0$|

对两列分别把各游走的净数及总数相加，即得 $(n,k)$ 和 $(W,v)$。特别地，擦去部分与余图平面中经过 $D$ 的部分可交换。这里断言的是计数表，不要求恢复原来插回骨架的次序。

记 $\mathbb E_D$ 为上述条件期望，$e=ij$ 的强度为 $t_e$。有
$$
 \boxed{\quad
 \begin{aligned}
    \mathbb E_D v_e &\le \mathbb E_D k_e
       =\frac{2t_e}N\,\mathbb E_D\langle s_i\cdot s_j\rangle_{m}
       \le \frac{2t_e}N,\\
    \operatorname{Cov}_D(W)&\preceq\operatorname{Cov}_D(n)
          \preceq\operatorname{diag}\big(\mathbb E_D k_e\big),
                 \qquad \mathbb E_D[W n^{\mathsf T}]=0 .
 \end{aligned}
 \quad}                                                              \tag{1}
$$
头两行的第一个不等式都在只读至少一端属于 $D$ 的边时取等。于是在三维最近邻零场自由盒或偶周期盒，
$$
             \mathbb E_D m_i(\eta)
                   \le \mathbf1_{\{i\in D\}}+6\beta/N.              \tag{2}
$$
对任意实边表 $f$ 还有
$$
       \mathbb E_D e^{f\cdot W}
              \le \mathbb E_D e^{f\cdot n}
              \le \exp\!\left[\sum_e t_e(\cosh f_e-1)\right].
                                                                         \tag{3}
$$

## 为什么可以交换

使用[主子式的变换 (3)](../inequality/erase.md#主子式的变换)的点半径平方变量及其 Laplace 变换。为避免与键强冲突，将变换参数写成 $d_i$。置 $B_{ij}=t_{ij}/2$，$M=\operatorname{diag}(d)-B$。对任意有向步权 $z_{ij}$，令 $M(z)$ 把非对角元 $-B_{ij}$ 改成 $-B_{ij}z_{ij}$。将 $D$ 删去后的主子阵记为 $M_{D^c}(z)$。各 $d_i$ 暂取充分大。

给余图平面箭头加权 $z$，给擦掉的每一步加权 $w$。去掉骨架上固定的 $\prod_{ij\in\gamma}B_{ij}$ 后，未归一化的联合变换为
$$
   \boxed{\quad
       (\det M)^{-(\alpha-1)}
            (\det M(z))^{-1}
                   \frac{\det M_{D^c}(w)}{\det M(w)} .
   \quad}                                                           \tag{4}
$$
前两项是 $N-2$ 个实坐标和一个复坐标的高斯积分，给复坐标的两种箭头加相应步权。最后一项来自每个保留顶点处、在最后一次离开它以前的任意闭游走。不能再经过已经保留并离开的顶点，故各个对角逆元的主子式比依序相消，有向步权任意也成立。这里分开标记开迹与余图并不要求变形后的原图保持同旋不变。可以先在无色展开中标记开迹全部步，给余图另选平面，逐项使用[完整路与擦圈](../inequality/erase.md#完整路与擦圈)的停留时间积分，最后给保留步去掉标记。

将每个行列式写成对角因子乘 $\exp\operatorname{Tr}\log$ 的级数。所得共同对角因子是
$\prod_i d_i^{-\alpha-\mathbf1_{\{i\in D\}}}$。对每个长度 $l$ 的带起点有向闭游走，指数中的基本权为
$$
                    \frac1l\prod_{ij\ {\rm 按步}}\frac{B_{ij}}{d_i}.
$$
它可乘 $\alpha-1$，或乘 $\prod z_{ij}$，或只在经过 $D$ 时乘 $\prod w_{ij}$。最后一项在避开 $D$ 时因主子式分子而完全消去。展开指数后全部系数非负。逐项逆变换时一个位置只读取三类闭游走在此的访问数之和，故给定无标记闭游走后，类别选择及走向的概率完全不变。各点半径平方置一即得所列构造。变换也可以只作形式幂级数的计算，对给定的各边重数一项项反演，再由实际配分的绝对收敛求和。

给定游走几何，方向独立对称，故协方差只需相加各个闭游走净数向量的外积。三列标记互斥，给出 (1) 的第一步及交叉零。两向箭头总数的期望由平面边强求导及共同旋转得到。给定完整迹时，对余图平面沿 $f$ 加转角，配分对数的负二次导数为
$$
 \sum_{e=ij}t_e\langle s_i^1s_j^1+s_i^2s_j^2\rangle_m f_e^2
     -\left\langle\left(\sum_{e=ij} t_e f_e
                       (s_i^1s_j^2-s_i^2s_j^1)\right)^2\right\rangle_m .
$$
左侧即相应净流方差，平均得 (1)。将擦掉的闭游走在 $i$ 的端数除二，加骨架在 $i$ 的一次访问即得 (2)。最后对方向平均指数，因 $\cosh\ge1$，擦去部分只使用余图平面中碰 $D$ 的游走，故有 (3) 的第一步。第二步在圆周展开中把角差改为复平移，取模时增加的指数至多为右边所列各项的和。

## 真实热导数中的骨架项

记[净流热读数](jump.md#结论)为 $a_t$，所用对称跳测度为 $J_t$。定义两项与骨架次序无关的量，
$$
 \begin{aligned}
  H_e(D)&=(1-2/N)\mathbb E_D a_{t_e}(n_e)
                   +(2/N)\mathbb E_D a_{t_e}(n_e+W_e),\\
  g_e(D)&=(2/N)\int(1-\cos\varphi)\,
           \mathbb E_D \cos\!\big((n_e+W_e)\varphi\big)\,dJ_{t_e}.
 \end{aligned}
$$
在带 $s_x\cdot s_y$ 源的平面展开中，开迹以 $2/N$ 的概率进入所读平面，方向对称，另以 $1-2/N$ 的概率完全不读。由骨架为自避路，每边上的 $b_e(\gamma)$ 只取 $0,\pm1$。于是[真实边导数 (1)](jump.md#结论)给出
$$
 \boxed{\quad
   t_e\partial_{t_e}\log G_{xy}
           =\mathbb E_\gamma\!\left[H_e(D)
                           +\mathbf1_{\{e\in\gamma\}} g_e(D)\right]
                  -\mathbb E_0 a_{t_e}(n_e).
 \quad}                                                             \tag{5}
$$
最右为未加任何源的原图读数。此式是对整张图求导后再按骨架拆分读数，没有对每个骨架条件概率单独求导。

在最大度至多六、$0<t_e\le0.253N$ 时，
$$
       \boxed{\qquad 1/100\le g_e(D)\le
                      \frac{t_e L_N'(t_e)}{L_N(t_e)}<1 .\qquad}     \tag{6}
$$
此处弱上界适用于所有边强，下界覆盖三维所有候选逆温度。确实磁化为零要求 $\beta\le N G(0)$，而[格林值界](../../../ising-to-o-n/work/phase-diagram/direction.md)给 $G(0)<0.253$。

写 $t=t_e$、$Z=n_e+W_e$。由 (1) 及余图在任意单点给定实际半径及所有邻点后的方向均值，
$$
  \mathbb E_D Z^2\le (4t/N)\mathbb E_D\langle s_i\cdot s_j\rangle_m
                          \le (4t/N)L_N(6\cdot0.253N).
$$
$L_N'(s)=1-L_N(s)^2-(N-1)L_N(s)/s>0$，故 $L_N(6\cdot0.253N)\le17/20$。用[跳代价 (3)](jump.md#结论)先把 $J_t$ 换成 $J_0$，得到
$$
        \frac2N\int(1-\cos\varphi)\mathbb E_D\cos(Z\varphi)\,dJ_0
                  =\Pr_D(Z=0)+\frac{N-2}{2N}\Pr_D(|Z|=1).
$$
换回的损失至多为 $(2/N)\int(1-\cos\varphi)d(J_0-J_t)=1-t L_N'/L_N$。由 $L_N(t)=t/(N+tL_{N+2}(t))$，
$$
  1-\frac{tL_N'}{L_N}=t(L_N-L_{N+2})
                   \le \frac{2t^2}{N(N+2)}.
$$
这里使用 $L_{N+2}(t)\ge L_{N+4}(t)$，由球面幂级数或相邻比的[差分式](../inequality/bethe.md#单边比值的两个差分)可得。于是
$$
     g_e(D)\ge 1-4\cdot0.253\cdot17/20-2\cdot0.253^2>1/100.
$$
上界直接由 $\cos(Z\varphi)\le1$，严格小于一由相邻比严格递减。

## 一条边的精确关系

当 $e$ 至少一端属于 $D$ 时，令 $u=1-\cos\varphi$，定义
$$
          A(u)=\mathbb E_D\cos(n_e\varphi),\qquad
          B(u)=\mathbb E_D\cos((n_e+W_e)\varphi).
$$
则
$$
                   B(u)=A(u)+uA'(u),\qquad A'(u)\le0.              \tag{7}
$$
确实对 $e$ 的两个方向分别乘 $e^{\pm\mathrm i\varphi}$ 后，$\det M(z)/\det M$ 是 $1+c u$，因行列式每一项至多含一次该边的非零净通过，且反向系数相同。$M_{D^c}$ 没有这条边。故 (4) 中 $A,B$ 的未归一化变换分别多出 $(1+cu)^{-1}$ 和 $(1+cu)^{-2}$。用 $1+u\partial_u$ 便从前者得到后者。可逐项取逆变换，边的指数矩保证逐阶微分合法。

对任意边，即使不碰 $D$，按同样公式定义 $A,B$ 都有 $B\le A$。事实上给定完整迹时，余图的特征函数为[真实扭转配分比](circulation.md#一条迹与余图)，实且严格正，读入 $W$ 后只多乘一个至多为一的余弦。故所有边都有 $H_e(D)\ge\mathbb E_D a_{t_e}(n_e)$，而碰 $D$ 的边再由 (7) 的等式得到 $A'(u)\le0$。

若碰 $D$，再用 $W_e$ 与 $n_e$ 的交换和同一配分比的 Jensen 下界，
$$
  e^{-2t_e u/N}(1-A(u))\le A(u)-B(u)
                           \le 1-A(u).
$$
因此 $1-A(u)$ 从小角到整圈有统一比较。具体地，在非恒零时，
$$
   e^{-2t_e u/N}\le\frac{d\log(1-A(u))}{d\log u}\le1,\qquad
   e^{-2t_e u/N}\mathbb E_D n_e^2
                 \le\frac{1-A(u)}u\le\mathbb E_D n_e^2.
$$
第二式在恒零时也成立。直接积分还给
$$
  \left(1+\frac2N e^{-4t_e/N}\right)\mathbb E_D a_{t_e}(n_e)
             \le H_e(D)\le
           \left(1+\frac2N\right)\mathbb E_D a_{t_e}(n_e).
$$

对 (5) 求和，若真实总热导数非正，便要求 $\sum_e(\mathbb E_0 a_{t_e}(n_e)-\mathbb E_\gamma H_e(D))$ 至少为平均擦圈长度的 $1/100$。这里还没有将此种余图亏损排除。
