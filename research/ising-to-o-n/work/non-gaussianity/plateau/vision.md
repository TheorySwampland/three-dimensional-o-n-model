# 光滑变轴的一根真磁腿可以由垂轴恢复

**研究推导，待复核。** 稳定尺度上的一个光滑变轴即足以使[条件 Ising 的直连量](moving.md)依概率消失。角差可以任意小，只须梯度在磁窗附近不为零。证明中的读数只用到一枚无迹张量和一根磁腿。其三次 Wick 项在对数平均中消失，一次收缩却恰好恢复未读的主动轴。

## 结论

取三维最近邻零场球面、偶周期磁化率端点、W 和[纯牛顿平台](selector.md)的可积纪录，$N\ge3$ 固定。先送偶周期热力学极限，后送格距极限。设 $\varphi$ 为固定实光滑紧支函数，在格点用 $\varphi_i=\varphi(i/R)$，以[变轴式](moving.md#有限图)记 $x,y,W$。取 $W$ 内一根固定实轴 $z$。记 $\mathcal B$ 为全体垂轴 $y,W$ 的资料。磁窗都用
$$
         X_R(h)=\frac{\sqrt2}{R^3\sqrt{g_R}}
                          \sum_i h(i/R)x_i
$$
的规范，$Y_R,Z_R$ 同理。写 $\Omega=\{|\nabla\varphi|>0\}$。

对任意实光滑紧支 $h$，$\operatorname{supp} h\subset\Omega$，有
$$
          \mathbb E\operatorname{Var}(X_R(h)\mid\mathcal B)
                                      \longrightarrow0 .           \tag{1}
$$
可只用 $\Omega$ 内的观测。更精确地，重构 $X_R(h)$ 只需垂轴给出的 $Y_R$ 和

$$
         D_R(v)=\frac1{\alpha m_R}\sum_i v(i/R)
                            \left(1-y_i^2-|W_i|^2-z_i^2\right),
           \qquad m_R=R^3b_R,\quad \alpha=1/\sqrt2 .
$$

取非零非负光滑紧支的两端窗 $f,g$，只需 $\operatorname{supp} f\subset\Omega$。用相应格点磁窗取 $U_\varphi$ 为[直连量 (1)](moving.md#有限图)，则
$$
        \boxed{\quad
          \mathbb E U_\varphi\longrightarrow G(f,g)>0,\qquad
          \mathbb E U_\varphi^p\longrightarrow0
                                   \quad(0<p<1).
           \quad}                                                    \tag{2}
$$
原律和 $U_\varphi$ 偏置律的分离可只读 $\Omega$ 内的 $D_R,Y_R,Z_R$。此处的 $\varphi$ 无需随 $R$ 变动，取 $\varphi$ 为任意非零斜率的仿射函数在磁窗邻域的光滑延拓即可。

## 两个极限律

令 $\Phi$ 为 $N$ 轴独立磁高斯场，核 $G(u-w)=1/|u-w|$。沿用同一组光滑变轴，写其投影为 $X,Y,Z$。记
$$
                    Q=\tfrac12\big({:X^2:}-{:Z^2:}\big).
$$
各个 Wick 平方用本身高斯律的均值定心。因变轴光滑，先取原轴 Wick 张量再逐位置转动给出同一结果，可由 $G^2$ 局部可积和高斯收缩直接逼近。


原律下 $1-y_i^2-|W_i|^2=x_i^2$，故 $D_R$ 是一枚无迹张量的读数。按[纯张量联合律](../frequency/residual.md#等式)，
$$
                 (X_R,Y_R,Z_R,D_R)\ \Longrightarrow\ (X,Y,Z,Q) .
                                                                    \tag{3}
$$
若改按 $U_\varphi/\mathbb E U_\varphi$ 偏置，则只看垂轴可读的三份量，有
$$
              (Y_R,Z_R,D_R)\ \Longrightarrow\ (Y,Z,Q+L) .           \tag{4}
$$
这里 $L$ 是独立于 $\Phi$ 的布朗参考桥占用，核 $G$，端窗 $f,g$，已经除去 $\alpha$。确实[变轴式 (1)](moving.md#有限图)中的余弦总损失为 $O_\varphi(R b_R)=o(1)$，同时得到 (2) 的一次矩。去掉余弦后在平方半径 $1-T$ 的末图读真实垂轴，此时括号中的量成为末图 $x_i^2-z_i^2$ 再加 $T_i$。按[指定桥后的张量](../thickness/square.md#指定桥以后的无迹张量)及[占用与余图磁场的独立](../saturation/shift.md#保留全部余图磁场后的低阶时间)，即得 (4)。变轴矩阵的每个系数都可并入光滑测试，故这两式都只用固定方向的原有结论。

## 一次收缩

取非负、径向、光滑紧支的单位积分核 $\eta$，写 $A_l(u)=(\eta_l*A)(u)$，$C_\eta=G(\eta,\eta)>0$。对紧支实光滑 $v$ 和空间坐标 $j$ 作读数

$$
       B_l(v;D,Y)=l\int v(u)D_l(u)\partial_jY_l(u)\,du .
$$
对 $D=Q$ 和 $D=Q+L$ 都有
$$
        \boxed{\quad
            \frac1n\sum_{a=1}^n B_{2^{-a}}(v;D,Y)
             \ \longrightarrow\
                -\frac{2 C_\eta}{3}\,X(v\,\partial_j\varphi)
                        \quad\text{于二阶均方。}
             \quad}                                                 \tag{5}
$$

先取 $D=Q$。由于 $Z$ 与 $Y$ 独立，唯一的一次收缩来自 $X$ 与 $Y$。二者的协方差为
$$
       C_{XY}(w,t)=\frac{\sin(\varphi(w)-\varphi(t))}{|w-t|}.
$$
收缩后的一阶项即 $X$ 作用在
$$
     v_l(w)=l\iint v(u)\eta_l(u-w)\eta_l(u-t)
                                    \partial_{t_j}C_{XY}(w,t)\,du\,dt.
$$
导数在分布意义与去掉对角的普通函数相同，因原核有界。写 $r=w-t$，则
$$
       \partial_{t_j} C_{XY}(w,t)
         =-\frac{\partial_j\varphi(w)}{|r|}
            +\frac{r_j\,r\cdot\nabla\varphi(w)}{|r|^3}+O(1)
                              \qquad (|r|\le1).
$$
把 $v(u)$ 换为 $v(w)$ 仅有 $O(l)$ 的总误差。两枚核卷积径向，故后一主项积分是前一项的负三分之一。这给出
$v_l\to-2 C_\eta v\partial_j\varphi/3$ 在固定紧集上的一致收敛，因而也在 $G$ 范数下收敛。


## 其余项

取 $l\le s\le1$，在两个中心 $u,v'$ 作三次 Wick 项的相互收缩，先不计前系数 $l,s$。记 $d=s+|u-v'|$。若两枚导数腿相接，核界为 $C d^{-3}$，剩下两条线平滑后的乘积为 $O(d^{-2})$。第一界在远处分离时直接两次微分，在近处把两次微分都放在较宽的核上，用 $G$ 局部可积即可。具体地，$Y$ 的两点核是 $G$ 乘光滑系数，先对较窄端分部，把落在 $G$ 上的导数移到宽端，光滑系数的导数只给较低次费用。第二界只用 $G^2$ 局部可积。

若两枚导数腿各接对面的 $X$，其余两腿相接，核界为 $C d^{-3}$。确实每枚交叉导数只需一份 $C G$。先把两枚导数腿的平滑位置各自积分，令 $w,w'$ 为两侧平方腿的位置，得到的界为
$$
       C\iint\frac{\eta_l(u-w)\eta_s(v'-w')\,dw\,dw'}
        {(s+|v'-w|)(l+|u-w'|)|w-w'|}.
$$
远处直接取界，近处首因子用 $1/s$，对 $w'$ 的另外两因子作 Cauchy，得到 $C/s^2$。这两类已穷尽三次项。
故两次积分后的三次项内积绝对值至多
$$
               C ls\int_{|r|\le C}(s+|r|)^{-5}\,dr
                                     \le C l/s .
$$
各估计可先把平方内磁场再平滑，然后由局部可积性去掉这次平滑。二进平均后三次项的方差为 $O(1/n)$。


最后，[参考占用二次矩密度 (3)](interface.md#参考占用在面上的极限)在紧集上至多 $C G$，且 $L$ 独立于 $Y$。因此 $B_l(v;L,Y)$ 的二阶矩至多
$$
            C l^2\int_{|r|\le C}(l+|r|)^{-4}\,dr=O(l).
$$
这就证明 (5)。

## 回到格点

在 $\Omega$ 上，任意实光滑紧支 $h$ 可写成
$$
            h=\sum_{j=1}^3 v_j\partial_j\varphi,\qquad
                  v_j=h\,\partial_j\varphi/|\nabla\varphi|^2 ,
$$
把系数在 $\Omega$ 外延零即可。故 (5) 在 (3)、(4) 两律中都能恢复同一份 $X(h)$，只用 $\Omega$ 内的测试，可省去首部有限个尺度。取有限尺度和固定精细的 Riemann 和后，都是有限个垂轴测试的乘积和。原律下这些乘积按所需矩收敛，因磁和张量的每个固定测试都有一致高矩。按先格距后加细积分、增大尺度数的次序，即得 (1)。

在两律的和下选取共同的几乎处处收敛子列，对可数多个测试同时恢复 $X$。连同可见的 $Z$，可在 $\Omega$ 中用平滑再取极限恢复 $Q$。原律中 $D=Q$，而 (4) 中 $D-Q=L$。后一差在 $\Omega$ 上几乎处处不是零测度，因为布朗参考桥从 $\operatorname{supp} f$ 起步，路径连续且时长严格为正。取一枚 $\Omega$ 内在该支撑上严格正的光滑紧支测试就可区分。


用有限测试上的有界连续函数在两律的和下逼近区分事件，传回格点得到两律的全变差趋一。像[变轴后的分数矩](moving.md#趋零的正密度)那样分别在事件和补集作 Hölder，得 (2)。

此证明在角幅趋零时没有给出一致的格距速度。若先固定任意小的非零角幅，再送格距，则 (1)、(2) 均成立。在恒定轴上真实磁腿对垂轴的条件均值却因符号对称恒为零。因此变轴角在零附近的任何一致均方连续性都会排除这些结论。

## 只观察一根变轴

(1) 还有如下加强。现改用任意光滑单位向量场 $n(u)\in\mathbb R^N$，在紧集外恒定。各点只给定
$$
              y_i=n(i/R)\cdot s_i .
$$
在三维的任一开集 $O$ 中，仅由 $O$ 内的这根轴，便能在二阶均方下恢复每一份格点磁读数
$$
          \frac{\sqrt2}{R^3\sqrt{g_R}}
              \sum_i v(i/R)\,\partial_j n(i/R)\cdot s_i ,
                \qquad v\in C_c^\infty(O),\quad j=1,2,3 .          \tag{6}
$$
这里的恢复仍指条件方差的期望趋零。因此原来的 (1) 只需 $y$。若 $n$ 在 $O$ 中的微分处处秩 $N-1$，则能恢复 $O$ 内的**全部**磁场。这一点在三、四分量均可实现，例如在一座有界盒内把 $(1,u_1,\ldots,u_{N-1})$ 归一化，盒外光滑截断后几项再归一化。确实此时 $n$ 与三个导数张成颜色空间，任意向量测试可用光滑系数表示，将列矩阵记为 $A$ 时取右逆 $A^{\mathsf T}(AA^{\mathsf T})^{-1}$ 即可。

写 $Y=n\cdot\Phi$，$P(u)=I-n(u)n(u)^{\mathsf T}$。仅用 $y$ 就有磁极限 $Y$ 以及

$$
    \frac1{\alpha m_R}\sum_i (y_i^2-1/N)\delta_{i/R}
          \ \Longrightarrow\ \tfrac12{:Y^2:}
                                      -\frac1{2N}\sum_{a=1}^N{: \Phi_a^2:}.
$$
所以用 $Y$ 再取局部 Wick 平方，便读得
$Q_\perp=\frac12{: \Phi^{\mathsf T}P\Phi:}$。在 (5) 内以 $Q_\perp$ 代 $D$，一次收缩的向量核改为
$$
     \partial_{t_j}\big(P(w)n(t)G(w-t)\big)
        =\frac{\partial_j n(w)}{|r|}
          -\frac{r_j\, (r\cdot\nabla)n(w)}{|r|^3}+O(1),
                     \qquad r=w-t .
$$
这是因 $P(w)n(w)=0,\ P(w)\partial_j n(w)=\partial_j n(w)$。三次项的界仍相同，每根交叉导数先由 $P(w)$ 投到正交方向，再用 $C G$ 控制。因此二进平均恰趋于
$2 C_\eta\Phi(v\,\partial_j n)/3$。按外层对数平均的次数、每个固定尺度的积分精度、内层 Wick 平方精度依次选定，再送格距，就得到 (6)。这一加强只在原律中陈述，(2) 的分离仍使用所有垂轴。
