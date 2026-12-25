# 冻结大场下的半径后改变外场

**研究推导，待复核。** 在[大纵场的条件律](stiff.md)中，半径按纵场 $t p$ 下的分布先抽好。然后对这份固定半径重新取样，纵场可改为另一函数 $t h$。只要 $h$ 与 $p$ 两侧可比，磁场的主值仍由**原先**的 $p$ 决定，横向涨落则变成一份带势的高斯场。关键是把条件配分的对数除以 $t^2$ 再作解析延拓，这样无须比较两份半径分布，也无须在 $p$ 处控制指数阶纵向残差。

## 设定及结论

完全沿用[大纵场的设定](stiff.md#设定)。特别是三维最近邻球面、固定有限整数 $N\ge3$、$\beta_*$、W 及可积纪录的纯牛顿平台。给出 $X,Y_1,\ldots,Y_d$ 以外的全部真实轴，$1\le d\le N-2$。先取热力学及格距极限，再送 $t\to\infty$。令
$$
     G(x)=|x|^{-1},\quad \mathcal L=-\Delta/(4\pi),\quad
     0\le p\in C_c^\infty(\mathbb R^3),\quad p\ne0,\qquad P=Gp .
$$
下文测试窗全取实光滑紧支，称 $a$ 受控是指 $|a|\le C_a p$，允许其支撑接触 $p$ 的零点。

在旧场 $t X_R(p)$ 所取半径下，记 $\pi=\pi_p$ 为原来的条件律，$\pi_h$ 为改成 $t X_R(h)$ 后的条件律，
$$
    \pi_h(F)=\frac{\pi(F\exp(t X_R(h-p)))}{\pi(\exp(t X_R(h-p)))} .
$$
取 $c p\le h\le C p$，$c>0$。置
$$
                       G_h=\left(\mathcal L+\frac{h-p}{P}\right)^{-1}.
$$
算子按 $\dot H^1$ 的二次型定义。对有限套受控窗 $a,b$，
$$
 \boxed{\begin{aligned}
     \frac1{t^2}\log\pi(\exp(t X_R(h-p)))
                        &\longrightarrow\int (h-p)P ,\\
     \pi_h X_R(a)/t    &\longrightarrow\int aP,\\
     \operatorname{Cov}_{\pi_h}(X_R(a),X_R(b))
                        &\longrightarrow 0,\\
     \pi_h[Y_{i,R}(a)Y_{j,R}(b)]
                        &\longrightarrow\delta_{ij}G_h(a,b).
 \end{aligned}}                                                      \tag{1}
$$
这些收敛以旧半径为随机源，依概率且在各固定有限次平均范数中成立。在 $\pi_h$ 下，各受控窗的 $Y_{i,R}$ 联同中心化的 $X_R-\pi_h X_R$ 的条件多项式矩也收敛，极限是 $d$ 份相互独立的协方差 $G_h$ 的高斯场及零场。横轴均值始终为零。

对 $h$ 作任意固定次受控方向微分，(1) 各行仍成立。例如对任意受控 $k$，
$$
     t\operatorname{Cov}_{\pi_h}
          (X_R(k),Y_{i,R}(a)Y_{i,R}(b))
                    \longrightarrow -\int (k/P)(G_h a)(G_h b).
                                                                    \tag{2}
$$
这里只在 $h$ 邻域计算条件律的响应，并不改变外部已抽到的半径。

## 配分的解析界

在有限周期图工作。让纵场 $u$ 在 $p$ 加有限多个受控窗的复线性组合中变化，横场 $v_1,\ldots,v_d$ 也在有限个受控窗的复线性组合中变化。记
$$
       F(u,v)=\frac1{t^2}\log\pi\exp\left(
            t X_R(u-p)+t\sum_{\ell=1}^d Y_{\ell,R}(v_\ell)\right) .
$$
取系数空间中满足
$$
                 \operatorname{Re}u-|\operatorname{Im}v|\ge c' p
                        \qquad\text{对某个 } c'>0
$$
的开凸域 $\mathcal D$。这里严格余量和每个方向受控保证开性。由[球面锥无零点定理 (1)](../../continuity/cone-source.md#实铁磁图)，$F$ 有在 $(p,0)$ 取零的单值解析分支。确实将每点的实际半径吸入场和边，半径几乎必然为正。对 $p$ 为零的点可先在第一轴另加一个趋零的严格正实场，再用 Hurwitz，原点归一保证极限不恒零。

在任一有界系数集上 $\operatorname{Re}F$ 受有限多个实参数处的 $F$ 的最大值控制。确实先对积分取绝对值，再取包含全部实部的实方盒，实对数配分的凸性给出角点上界。角点不要求仍在 $\mathcal D$ 内，此处只取实对数。每个角点 $(u,v)$ 上，
$$
   \mathbb E\exp(t^2 F(u,v))
     \longrightarrow
        \exp\!\left\{\frac{t^2}2
             \left(G(u,u)+\sum_\ell G(v_\ell,v_\ell)-G(p,p)\right)\right\}
$$
在固定 $t$ 的格距极限成立，因为左边直接是两份真实磁倾斜配分之比。故 $t\ge1$ 时这个最大值的正部具有所有固定阶一致矩上极限。对任一紧集，取包含它和基点的稍大有界凸域，其闭包仍在 $\mathcal D$ 内。以上界加一减去 $\operatorname{Re}F$ 是正调和函数，经内点 Harnack 及内点梯度估计控制其实部和一阶导数。再由解析性、基点取零和内部线段积分得到
$$
            \limsup_{t\to\infty}\limsup_R
                 \mathbb E\sup_K |F|^j<\infty
                      \qquad (K\Subset\mathcal D,\ j<\infty).
                                                                    \tag{3}
$$
任意固定阶导数也有此界。特别沿任意对角列，只要各角点上所用磁矩极限都已达到，就有紧开拓扑下的正规族概率紧性。

## 在原方向计算任意阶响应

[纵向残差的条件矩极限 (1)](stiff.md#结论)可以同时用于所有受控窗。具体地，对 $a$ 选 $a_\epsilon=a\chi(p/\epsilon)$，光滑截断在 $[0,1]$ 为零，在 $[2,\infty)$ 为一。横向磁窗差由真实高斯矩控制。纵向用[总平方残差 (4)](stiff.md#扣去可测的总平方)处理
$t(X_R-\pi X_R)(a-a_\epsilon)$，在每个固定 $t$ 的格距极限，右侧由各个中心高斯场的半平方对 $(a-a_\epsilon)/P$ 的矩控制，常数与 $t$ 无关。由于 $P$ 在 $\operatorname{supp}p$ 有正下界，该函数一致趋零且支集固定。用 $G^2$ 局部可积和固定阶高斯混沌矩界即可去截断。条件多项式矩用 Jensen 和 Hölder 传递。

仍记 $\Psi_\ell$ 为独立中心牛顿高斯场，写
$$
                  B(k)=\frac12\sum_{\ell=1}^d
                                 {:}\Psi_\ell^2{:}(k/P).
$$
由上述结论，在 $(p,0)$ 处，
$$
 \begin{aligned}
        \partial_{u,a} F &=\pi X_R(a)/t\longrightarrow G(p,a),\\
        \partial_{u,k_1}\cdots\partial_{u,k_j}F
                   &=t^{-2}\kappa_\pi\left(t X_R(k_1),\ldots,
                                             t X_R(k_j)\right)
                                      \longrightarrow0\quad(j\ge2).
 \end{aligned}
$$
确实累积量中各腿可先条件定心，然后改用 $-B(k_i)$ 的联合矩。
对于横向二阶导数，任意 $j\ge0$ 有
$$
 \begin{aligned}
  &\partial_{u,k_1}\cdots\partial_{u,k_j}
           \partial_{v_i,a}\partial_{v_l,b}F(p,0)\\
  &\qquad\longrightarrow
         (-1)^j\kappa\left(B(k_1),\ldots,B(k_j),\Psi_i(a),\Psi_l(b)\right)\\
  &\qquad=
    (-1)^j\delta_{il}\sum_{\sigma\in S_j}
           \langle a,G M_{\sigma(1)}G\cdots M_{\sigma(j)}G b\rangle,
                    \qquad M_i=k_i/P .
 \end{aligned}                                                       \tag{4}
$$
这里 $M_i$ 表乘法。最后一步直接用 Wick 配对，联合累积量只留连通项，两根单腿之间必须依次经过全部二次顶点，顶点的两种朝向恰抵各自的 $1/2$。取平滑核后去掉平滑可直接由高斯混沌的矩收敛得到，右端的有限链积分也绝对收敛，因为窗有紧支，链上每一步只有一个局部可积的奇点。

## 延拓

在实轴上由分部积分有
$$
       \frac1{4\pi}\int|\nabla w|^2
        =\frac1{4\pi}\int P^2|\nabla(w/P)|^2+\int\frac pP|w|^2
                   \qquad (w\in C_c^\infty).
$$
故在 $\mathcal D$ 的纵轴切片上，$\mathcal L+(u-p)/P$ 的型实部至少是 $\min(1,c')$ 倍的自由能量。乘法项按 $\dot H^1$ 连续，可用紧支有界性及 Sobolev 嵌入。
由强制性和局部 Neumann 级数，这份逆在该切片上解析，且在 $u=p$ 的各阶导数正给出 (4)。

现在用 (3) 抽取任一解析极限。在 $(p,0)$ 的纯纵向及两次横向导数再带任意次纵向导数，各 Taylor 系数已经依概率趋于确定值。取可数个系数的同时结论，解析唯一性即给出整个纵轴切片上
$$
        F_\infty(u,0)=\int(u-p)P,\qquad
        \partial_{v_i,a}\partial_{v_l,b}F_\infty(u,0)
                                               =\delta_{il}G_u(a,b).
$$
这也可按反证选取格距和 $t$ 的对角列，令前 $j$ 个系数和紧集控制在第 $j$ 步同时成立。由于所用极限读数唯一，它们在原次序下依概率收敛，并由更高阶的 (3) 升为各固定有限次平均范数收敛。

各磁腿的条件二阶累积量是 $F$ 的相应二阶导数，混合纵横项由对称为零。$j\ge3$ 阶的累积量等于 $t^{2-j}$ 倍的相应导数，故由 (3) 消失。这证明 (1) 和全部中心矩结论。每添一次对 $h$ 的响应只再加一个解析导数，同理得到 (2) 及其高阶形式。
