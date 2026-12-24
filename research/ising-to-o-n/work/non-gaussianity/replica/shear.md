# 保持一根零方向的旋转把相对分流写成真实角流乘积

**研究推导，待复核。** 任意有限零场铁磁单位球面图，固定有限 $N\ge3$，每条边的作用为 $\beta_{ij}s_i\cdot s_j$。记 $z_i=s_i^1+\mathrm i s_i^2$，$Y_i=s_i^3$，均为实际单位。取非负窗 $p,W$，整数 $k\ge1$，并置
$$
   A=\langle z_o^k e^{\bar z_W}\rangle>0,\qquad
   k\lambda(u)=\langle z_o^k\bar z_u e^{\bar z_W}\rangle/A,\qquad
   [H]=\langle z_o^k z_p e^{\bar z_W} H\rangle/A .
$$
约定 $[\,\cdot\,]$ 的分母只用 $A$，且不把它当作正泛函。$\lambda$ 即[两窗角流](ward.md)中最后一枚反端的相对响应。

## 两个分离的截面

任取实函数 $\phi,\psi$，均在 $o$ 为零、在 $p$ 的支撑为一。各无向边任取一个方向，置
$$
 \begin{aligned}
    J_\phi&=\sum_{ij}\beta_{ij}(\phi_i-\phi_j)
                          (\bar z_i Y_j-Y_i\bar z_j),\\
    B_{\phi,\psi}&=\sum_{ij}\beta_{ij}(\phi_i-\phi_j)(\psi_i-\psi_j)
                                                        \bar z_i\bar z_j .
 \end{aligned}
$$
那么
$$
     \boxed{\qquad [B_{\phi,\psi}]-[J_\phi J_\psi]=2k\lambda(p).\qquad}   \tag{1}
$$
特别在两组变角边互不相交时，保留的两份真实最近邻角流有
$$
                       -[J_\phi J_\psi]=2k\lambda(p).
$$
还有任意实窗 $u$ 下的线性式
$$
    \boxed{\qquad
      [J_\phi Y_u]=\mathbb E_0 V_\Gamma(p,u)-T(p,\phi u).
             \qquad}                                               \tag{2}
$$
这里 $\mathbb E_0$ 是给定 $k$ 条 $o\to W$ 桥的平均，$\Gamma$ 为余图，$T$ 用[两窗角流](ward.md)的定义。取 $u=p$ 后，右边恰是 $T(p,p)$ 中所有交叉项之和的相反数。

把 $w=e_1-\mathrm i e_2,\ v=e_1+\mathrm i e_2$ 看作颜色列向量，置
$$
       L=\mathrm i(w e_3^{\mathsf T}-e_3 w^{\mathsf T}),\qquad
       L^{\mathsf T}=-L,\quad Lw=0,\quad L^2=ww^{\mathsf T},\quad L^3=0.
$$
则 $e^{-tL}v=v+2\mathrm i t e_3+t^2 w$。可用这种复正交变换在球面积分中换元。有限图上先对多项式用球面矩的双线性缩并，再在固定复紧集用指数级数一致逼近即可。

考虑左边将 $z_p$ 换成 $z_p+2\mathrm i tY_p+t^2\bar z_p$。在每点作 $s_i\mapsto e^{-t\phi_i L}s_i$，全部外腿回到原值，因 $w$ 不变，且 $\phi$ 在规定位置取零和一。每条边的作用改为
$$
   \beta_{ij}s_i^{\mathsf T}e^{t(\phi_i-\phi_j)L}s_j
     =\beta_{ij}\left(s_i\cdot s_j+
          \mathrm i t(\phi_i-\phi_j)(\bar z_iY_j-Y_i\bar z_j)
          +\tfrac12t^2(\phi_i-\phi_j)^2\bar z_i\bar z_j\right).
$$
比较二阶系数即有 (1) 的同窗式。改用 $t\phi+t'\psi$，$p$ 上参数为 $t+t'$，取混合项即有 (1)。

再在换元前多乘 $Y_u-\mathrm i t\bar z_{\phi u}$，换元后此项为 $Y_u$。比较一次系数得
$$
       [J_\phi Y_u]=
           2\langle z_o^k Y_pY_u e^{\bar z_W}\rangle/A-T(p,\phi u).
$$
两枚第三色标签只能彼此相接，其普通桥单位恰好还需外面的二，故第一项是 $k$ 条旧桥后余图的普通二点，即 (2)。

## 角图条件化

给定全部平面外的坐标 $U_i=(s_i^3,\ldots,s_i^N)$，以 $\langle\cdot\rangle_U$ 记条件平面角图。令
$$
     a(W)=\langle z_o^k z_p e^{\bar z_W}\rangle_U,\qquad
     R_i=\partial_i\log a,\qquad
     D_{ij}=-\partial_i\partial_j\log a,\qquad Q=RR^{\mathsf T}-D.
$$
各偏导对 $W$ 作。先取连通图、非零窗，则 $a>0$ 几乎处处。定义正测度 $\nu$ 为 $U$ 的原边缘乘 $a/A$，总质量为 $[1]$。由平面正展开 $Q$ 逐项非负，且 $D\succeq0$。后者因为 $a$ 是反端的齐次实稳定多项式，沿正背景和任意实方向的一元限制只有实根，再取连续延拓。

写 $J_\phi=\sum_i \bar z_i h_i$，其中 $h_i=\sum_{j\sim i}\beta_{ij}(\phi_i-\phi_j)Y_j$，并记
$$
     \mathcal E_\phi=[B_{\phi,\phi}]\ge0,\qquad
     \mathcal I_\phi=\int h^{\mathsf T}D h\,d\nu\ge0 .
$$
则
$$
   \boxed{\quad
     \mathcal E_\phi+\mathcal I_\phi
        =2k\lambda(p)+\int (R^{\mathsf T}h)^2d\nu
        \ \ge\
        2k\lambda(p)+
             \frac{(\mathbb E_0 V_\Gamma(p,u)-T(p,\phi u))^2}{[Y_u^2]} .
     \quad}                                                        \tag{3}
$$
零分母时末项取零。等式来自 (1) 的条件期望，不等式用 (2) 后在 $\nu$ 下 Cauchy。这是[两种条件旋转](../frequency/conditional.md)在固定同号标记之后、以一根零向量不动的版本。两项梯度积分允许同为无穷，等式可先在 $a\ge\epsilon$ 上按 $Q=RR^{\mathsf T}-D$ 计算，再用 $[J_\phi^2]$ 绝对可积和单调收敛。一般非负窗也可先加小正背景。

## 若一枚反端的相对响应发散

取[两窗角流](ward.md)的周期磁化率端点 $\beta_*$ 和 $\limsup_R Rg_R>0$ 分支。取 $r\ll s$，二荷比 $c_s/c_r\to1$。用壳形光滑概率窗 $p_r$，$h_s$ 用该页规定的任一外窗，置
$$
             p=\sqrt r\,p_r,\qquad W=h_s/\sqrt r,\qquad
                  L_*=1+\lambda(p).
$$
在这些单位下 $V(p,W)\to1$，$V(p,p)\lesssim1$，$S_W(p,p),S_p(p,p)\to0$。若 $L_*\to\infty$，则对任一上述截面有
$$
   \boxed{\quad
         \mathcal E_\phi+\mathcal I_\phi
                         \gtrsim_{k,p_r} \frac{L_*^2}{1+\log L_*} .
          \quad}                                                   \tag{4}
$$
常数只依赖模型及固定窗形。确实[两窗相对式 (1)](ward.md#固定图上一个相对估计)给 $T(p,p)\sim k L_*$，而[直达项 (1)](route.md#直达磁矩)给 $\mathbb E_0 V_\Gamma(p,p)\lesssim1+\log L_*$。同理
$$
                      [Y_p^2]\lesssim1+\log L_* .
$$
为核对此处的分母，令 $q=p$，对[未归一旧桥表 (2)](route.md#直达磁矩)用 $j=0,m=1$，该表先有 $k$ 条 $o\to W$，再有一条 $p\to W$。其质量为 $[1]$，由同号逐次上界一致有界。在它的余图上新增 $Y_p,Y_p$，只能两两相接，故读出 $V_{\Gamma'}(p,p)/2$。取 $n=\lceil 1+\log L_*\rceil$，用该处的 $n$ 阶上界和 Hölder 得所需估计。现在在 (3) 取 $u=p$。可先在充分大周期盒计算，取热力学下极限。

因此只要能在上述匹配列、任一隔开 $o$ 和 $p$ 的角函数上把 (3) 左边控制为 $O(L_*^{2-\delta})$，任意固定 $\delta>0$ 都足以排除这种发散。尚未得到该上界。这里没有假定 $[J_\phi^2]$ 非负，特别是 (1) 的分离式本身要求一份负的交叉矩。
