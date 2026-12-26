# 两条不同颜色的桥在同点接入时独立按时间取权

**研究推导，待复核。** 沿用[逐条保留率](palette.md)的三维临界球面、偶周期磁化率端点的周期选态、W、可积二荷纪录，固定有限 $N\ge3$，允许任意正 Yukawa 混合 $G$ 和非零余核。先热力学、格距，然后 $t\to\infty$。场为 $t(X_f+Y_f+Z_f)$，$f\ge0$ 光滑紧支，$G(f,f)=1,\ p=G*f$。

## 未改色的初始表

沿用[初始资料](palette.md#同窗三轴)，写
$$
             U_l=U_l(I),\quad V_l=V_l(J),\qquad
             u_{il}=U_l-U_l(I\setminus\{i\}),\quad
             v_{jl}=V_l-V_l(J\setminus\{j\}).
$$
这里 $i\in I$ 是一条 $X$ 源桥，$j\in J$ 是一条 $Y$ 源桥，$l$ 是格点。只计算各自的外点簇正振幅。$u_{il},v_{jl}\ge0$，逐点有 $\sum_i u_{il}\le U_l,\ \sum_j v_{jl}\le V_l$。给出这两批编号的任意权 $a_i,b_j\in[0,1]$，可以先看全部已给资料再指定。置
$$
 \begin{aligned}
        u_l(a)&=\sum_i a_i u_{il},\qquad
        v_l(b)=\sum_j b_j v_{jl},\\
        A&=\frac2{\alpha t^2}\sum_i a_i L_i,\qquad
        B=\frac2{\alpha t^2}\sum_j b_j L_j .
 \end{aligned}
$$
令 $\eta_\delta$ 为非负光滑紧支近似单位，$w$ 为实光滑紧支窗。有
$$
 \boxed{\begin{aligned}
      \frac{2}{m_R t^2}\sum_l w(l/R)u_l(a)V_l
                             &\simeq \frac\alpha2 A(w),\\
      \frac{2}{m_R t^2}\sum_l w(l/R)u_l(a)v_l(b)
                             &\simeq \frac\alpha4\int
                 \frac{w(x)}{p(x)^2}(\eta_\delta*A)(x)(\eta_\delta*B)(x)\,dx .
 \end{aligned}}                                                     \tag{1}
$$
$\simeq$ 取该页的均值范数及取限次序，第一行无须去平滑。也允许交换 $X,Y$。在第二行不仅可预先指定任意权，实际上
$$
   \lim_{\delta\downarrow0}\limsup_{t\to\infty}\limsup_R
          \mathbb E\sup_{a,b}
               \big|\text{第二行左端}-\text{第二行右端}\big|^l=0
                              \qquad (1\le l<\infty).                \tag{2}
$$

## 两次差分

给第一批源桥保留率 $1-r a_i$，第二批为 $1-s b_j$，$0\le r,s\le1/2$。多余的桥放入第三色。以 $\mathbb E_*$ 只平均本次抽签。按[覆盖表示](thin.md#一起处理补开的源边)，
$$
       0\le U_l-\mathbb E_* U_l(S)-r u_l(a)\le r^2 U_l .
$$
这是因为每份权的损失须整份编号集都被删去，只有单编号给一次项。外点补开在这里固定不变。第二色同理。给定初始资料以后两批抽签独立，故把[逐条保留率 (2)](palette.md#结论)中最后一行的抽签期望记作 $J(r,s)$，则有
$$
 \begin{aligned}
 \left|\frac{J(0,0)-J(r,0)}r
              -\frac2{m_R t^2}\sum_l w(l/R)u_l(a)V_l\right|
                   &\le C r J_{|w|}(0,0),\\
 \left|\frac{J(0,0)-J(r,0)-J(0,s)+J(r,s)}{rs}
              -\frac2{m_R t^2}\sum_l w(l/R)u_l(a)v_l(b)\right|
                   &\le C(r+s)J_{|w|}(0,0).
 \end{aligned}                                                       \tag{3}
$$
$J_{|w|}$ 用 $|w|$ 作窗即可，也可换成光滑正包络。其全部固定矩一致有界。

对固定的 $r,s$，取任意共同极限。$A,B$ 分别有密度 $A_*,B_*$，介于零和 $p^2$ 之间。由[两色轮廓](palette.md#结论)，
$$
                  J(r,s)=\alpha\int w
                        \sqrt{p^2-r A_*}\sqrt{p^2-s B_*}.
$$
因此 (3) 的两份差商分别趋于 $\alpha\int w A_*/2$ 和 $\alpha\int w A_* B_*/(4p^2)$，误差是 $O_w(r+s)$。在本页的 $A_*,B_*$ 上，卷积去平滑同样一致，因 $p^2-A_*/2,\ p^2-B_*/2$ 分别是保留率在 $[1/2,1]$ 的轮廓平方，可直接用[去平滑](palette.md#先只改变一轴)的预紧性。又 $p$ 在紧区有正下界。这就给 (1)。最后，未改色的格点资料确定以后，各端之差是系数表上的双线性式。绝对值的上确界可在两个零一表上取得，按编号排成有限序列取首个达到者即可。这种选择合法，故给出 (2)。

## 按接入点读两份桥

令 $\mathcal B$ 为一条 $f,f$ 参考桥的定标占用律。按
$$
             \mathcal B(dL)L(dx)
                       =\alpha p(x)^2\,dx\,\mathcal B_x(dL)           \tag{4}
$$
分解，$\mathcal B_x$ 是几乎处处定义的概率核。在初始图上有正测度
$$
       \Lambda_t=\frac2{m_R t^2}\sum_{i\in I,\ j\in J,\ l}
                  u_{il}v_{jl}\,\delta_{(l/R,L_i,L_j)} .
$$
对位置取紧支测试，两份占用取局部弱拓扑。则
$$
     \boxed{\qquad
         \Lambda_t\longrightarrow
              \frac\alpha4 p(x)^2\,dx\,
                    \mathcal B_x(dL)\mathcal B_x(dL') .
           \qquad}                                                  \tag{5}
$$
这里是依概率的弱收敛。确实取 $a_i=H(L_i),\ b_j=P(L_j)$，$H,P$ 连续，值在 $[0,1]$。由[源桥经验律](ghost.md#按一对源腿选出桥)及初始独立分色，
$$
        A_*(x)=p(x)^2\int H\,d\mathcal B_x,\qquad
        B_*(x)=p(x)^2\int P\,d\mathcal B_x .
$$
乘一枚固定紧支窗的时间可用占用高矩去截断。代入 (1) 的第二行即得乘积测试。用一侧取常数一得到两份边缘，故紧性和趋向确定极限均成立。

由 (4)，对几乎处处的 $x$，$\mathcal B_x$ 给出从该处切开的桥，$x$ 几乎必然在其占用的闭支撑上。因此真接入点不仅在两份定标占用支撑中，给定该点后三条资料中的两份占用还相互独立。该结论使用密度为 $u_{il}v_{jl}$ 的取点。若把一色的新增量换成该色**整个**外点簇，(1) 首行给出 $\alpha p(x)^2\,dx\,\mathcal B_x(dL)/2$。两种结论都是大场下的平均取点律，尚未将第二色撤场，也不把同一条源桥同时交给两色。
