# 单荷加真空的跨壳协方差和任意事件下的访问偏置

**研究稿，待复核。** 三维最近邻零场铁磁 XY，取 $\beta_\chi$ 的自由态。$G_{uv}$ 是点积二点函数，$g(s)=G_{0,se_1}$，$Q_s=[-s,s]^3\cap\mathbb Z^3$，$X_s=\sum_{x\in Q_s}G_{0x}$，$A_s=X_s/s^3$。距离用最大范数。令 $a=0,b=ne_1$，一份物理有向流的源为 $a-b$，另一份为独立真空，均以各自的有源配分归一。叠加同向箭头，在每点把入出口连同带标签的外腿独立均匀配对。以 $\gamma$ 记从 $a$ 到 $b$ 的唯一开迹，每点只计是否访问。

## 结论

取 $0<\kappa\le1$，要求 $g(n)\ge\kappa A_n$。任取非空有限集 $I$，其中的半径是互异的二进整数，均满足 $r\le n/64$ 和 $g(r)\ge\kappa A_r$。记
$$
 V_r=\{x:r\le |x|<2r\},\qquad
 D_r=\sum_{x\in V_r}\frac{G_{ax}G_{xb}}{G_{ab}}\asymp_\kappa X_r,
 \qquad N_r=\frac{|\gamma\cap V_r|}{D_r}.
$$
$D_r$ 用无限体积的二点函数。所有几何及系数固定后先取自由盒穷竭。对任意实系数 $c_r$ 有
$$
 \boxed{\quad
 \limsup_{\rm box}\mathbb E\Big(\sum_{r\in I} c_r(N_r-1)\Big)^2
                  \le C_\kappa\sum_{r\in I}c_r^2 .
 \quad}                                                            \tag{1}
$$
常数只依赖模型及 $\kappa$，不要求四点 Wick 反设。令 $m=|I|$，$S=m^{-1}\sum_{r\in I}N_r$。特别地，
$$
 \limsup_{\rm box}\sup_{0\le f\le1}
     \left|\mathbb E(fS)-\mathbb E f\right|\le C_\kappa m^{-1/2},
 \qquad
 \limsup_{\rm box}\Pr(|S-1|>t)\le C_\kappa/(mt^2)\quad(t>0).       \tag{2}
$$
这里 $f$ 可以读取整张图、整条迹及附加随机变量，亦可随自由盒改变。将每项 $D_r$ 换成相应的有限盒值，(1)–(2) 仍成立，此时 $S$ 的均值精确为一。用 $S$ 作密度等价于先均匀选壳，再按单访概率正比选点，最后条件于开迹命中此点。因此任何联合观测在这个操作前后的全变差均有 (2) 的界。

## 有限图上保留双访主项的系数一

在任意有限连通正耦合图上暂用该图的 $G$。用 $M_{ab}$ 表上述实验乘 $G_{ab}$ 的测度。对互异 $a,b,x,y$，置
$$
 L_1=\frac{G_{ay}G_{yx}}{G_{ax}},\qquad
 L_2=\frac{G_{xy}G_{yb}}{G_{xb}} .
$$
它们是端点分别为 $a,x$ 和 $x,b$ 时访问 $y$ 的概率。以下双访估计两边都保留主项，
$$
 \left|\frac{M_{ab}(x,y\in\gamma)}{G_{ax}G_{xb}}-L_2\right|
 \le L_1+2\sqrt{L_1L_2}+2G_{xy}^2+2G_{xy}\sqrt{L_2}.               \tag{3}
$$

具体用[整数背景开迹 (1)](../switch/background.md)中 $P=0,W=\{y\}$ 的删环表示。披露所有碰 $y$ 的闭迹和另一套箭头，记共同测度为 $\rho$，余图的点因子为 $0\le p_i\le1$，余荷为 $q$，$F_T$ 是余图带荷 $q+T$ 的未归一配分函数。在 $L^2(\rho)$ 取
$$
 e=F_0,\qquad u=p_a F_{a-x}/G_{ax},\qquad v=p_b F_{x-b}/G_{xb}.
$$
由该表示及一访换向，
$$
 \begin{aligned}
 &\|e\|=1,\qquad \|u\|,\|v\|\le1,\qquad
 \langle u,p_xe\rangle=1-L_1,\quad \langle v,p_xe\rangle=1-L_2,\\
 &M_{ab}(x,y\in\gamma)/(G_{ax}G_{xb})=1-\langle u,v\rangle .
 \end{aligned}
$$
设 $d_1=1-\langle u,e\rangle,d_2=1-\langle v,e\rangle$。由非负性和范数界，$0\le d_i\le L_i$，$\|u-e\|^2\le2L_1,\ \|v-e\|^2\le2L_2$。特别有
$$
 |1-\langle u,v\rangle-d_1-d_2|
       =|\langle u-e,v-e\rangle|\le2\sqrt{L_1L_2}.
$$
这里保留几何平均以利用两种访问概率的大小差。

为取下界，$e^2\,d\rho$ 正是两份真空下碰 $y$ 的圈的披露律。$1-p_x$ 非零要求其中有圈经过 $x$，故由[闭迹反转 (16)](../sector/annulus.md)有
$$
 D=\langle e,(1-p_x)e\rangle\le2G_{xy}^2.
$$
于是
$$
 0\le L_2-d_2=\langle v,(1-p_x)e\rangle
       \le D+\sqrt{2L_2 D}.
$$
合并即为 (3)。只需 (1) 对非负系数的上界时，直接用 $d_2\le L_2$ 即可，无须闭迹估计。

## 壳平均和协方差

现在回到格点，固定端点先让有限图估计的右端取自由极限。由[临界尺度比较](../infrared/scale.md)有 $A_R\le C(r/R)A_r$ 对 $R\ge r$，以及 $g(|z|_1)\le G_{0z}\le g(|z|)$。在合格尺度 $s$ 有 $g(\lfloor s/2\rfloor)\le C A_s\le C_\kappa g(s)$。由轴向对数凸性可知对固定整数 $d\ge1$ 有 $g(ds)\ge c_{\kappa,d}g(s)$。因而 $G_{ax}\asymp_\kappa A_r$ 于 $V_r$，给出 $D_r$ 的比较。还用到对 $|x|\le 2r$，
$$
 G_{xb}/G_{ab}=1+O_\kappa(r/n).
$$
确实，在 $n-6r$ 到 $n+6r$ 之间轴值每步之差由凸性至多 $C g(\lfloor n/2\rfloor)/n$，再用位置夹逼。

对 $r,R\in I$，$R\ge8r$，取 $x\in V_r,y\in V_R$。有
$$
 G_{xy}\le C A_R,\qquad L_1\le C_\kappa A_R^2/A_r,
 \qquad L_2\le C_\kappa A_R .
$$
把 (3) 乘 $G_{ax}G_{xb}/G_{ab}$ 后，主项恰为 $G_{ax}G_{xy}G_{yb}/G_{ab}$。其余各项的绝对值之和至多 $C_\kappa A_r A_R\sqrt{r/R}$，因为 $A_r\le C$。这些估计均指自由盒上极限。

为与单访概率的乘积比较，在壳平移时保留 $G_{yb}/G_{ab}$ 以免损失 $O(R/n)$。记 $w(y)=G_{yb}/G_{ab}$。由反射正性，对于 $|y|\le 3R,\ |x|\le2r$ 有
$$
 |w(y+x)-w(y)|\le C_\kappa\sqrt{r/n}.
$$
以 $a,b$ 的中垂面作反射，$y,y+x$ 在同侧。两自旋之差的反射范数平方为两个自反射二点减去两倍混合反射二点。三项对应的位移均为 $(n-2y_1)e_1+O(r)$，由前述轴向凸性和位置夹逼，范数平方至多 $C_\kappa (r/n)G_{ab}$。另一侧单自旋范数平方为 $G_{ab}$，用 Cauchy–Schwarz 即得，半整面同理。

将 $y$ 平移 $-x$ 后，$V_R$ 的对称差至多 $C r R^2$ 个点，其上 $G_{0y}\le C A_R$。故
$$
 \left|\sum_{y\in V_R}G_{xy}w(y)-
                     w(x)\sum_{y\in V_R}G_{ay}w(y)\right|
 \le C_\kappa R^3 A_R\big(r/R+\sqrt{r/n}\big).
$$
乘 $G_{ax}$ 并对 $x$ 求和，除以 $D_rD_R$，再用单访恒等式 $\mathbb E N_r\to1$，得到
$$
 \limsup_{\rm box}
  \left|\mathbb E[(N_r-1)(N_R-1)]\right|
      \le C_\kappa\sqrt{r/R}.                                       \tag{4}
$$

同壳时由[背景双访 (1)](../switch/background.md)直接有 $\limsup_{\rm box}\mathbb E N_r^2\le C_\kappa$。事实上双访概率至多 $C_\kappa A_r G_{xy}$，对角线由单访给出同一界，且 $\sum_{y\in V_r}G_{xy}\le X_{4r}\le C X_r$。由 Cauchy–Schwarz，(4) 也覆盖 $r\le R<8r$。二进尺度上该协方差上界的每一行绝对和一致有界。用 $2|c_rc_R|\le c_r^2+c_R^2$ 得 (1)，再用 Cauchy–Schwarz 与切比雪夫即得 (2)。

临界输入只在尺度比较中使用。此处未将访问集中传给同荷两开迹或折叠根。对那些实验仍需单独的换向或条件比较。
