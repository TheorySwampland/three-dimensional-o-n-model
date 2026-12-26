# 开迹的三枚有序时间标记

**研究推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$，无接触的磁四点 Wick 子列。用[双层重配开迹](opposite.md)的 $\mu_R,\mu,V,c,\eta_\ell,L$ 及端点权 $f,g$。记 $F=cf,\ J=cg$，$I(x,y,z)$ 表第一层在 $s<t<u$ 给三个位置取时间的测度，格点上为绝对时间，极限中为定标时间。则
$$
   \boxed{\qquad
      \int I(dx\,dy\,dz)\,d\mu
             =\tfrac18 F(x)c_{xy}c_{yz}J(z)\,dx\,dy\,dz .
           \qquad}                                                  \tag{1}
$$
只用无接触和 Wick，不要求历史幂或局部平方可积。以下先确定谁在中间，再从另一层取一次占据区分两端的顺序。

## 中点两侧不分方向

先在有限图，$x,y,z$ 互异且不与 $a,b$ 相同。记 $K'$ 为删去第一层 $a\to b$ 开迹后的有向核。则
$$
 \begin{aligned}
   &C(a+y-x-z)\,C(b+y-x-z)\\
   &\quad=8E_{ab}[I(x,y,z)+I(z,y,x)]\\
   &\qquad+2E_{ab}\left[T_x K'_{yz}K'_{zy}
                              +T_z K'_{yx}K'_{xy}\right].             \tag{2}
 \end{aligned}
$$
确实两角层的源为 $a+b+2y-2x-2z,a-b$。在第一层把 $x,y,z$ 的各两枚腿临时拼回，沿 $a$ 至 $b$ 的开放分量分情况。若三对都在这个分量，只能依次为 $x,y,z$ 或 $z,y,x$，中间为 $y$。按[分段反向](openword.md#时间高矩)，每枚标记给两种编号，共八种。否则只有 $x$ 或 $z$ 的一对在开放分量。若只有 $x$，给两种编号，剩余部分在删路后有 $y-z$ 和 $y-z$ 两份附加物理荷。如[末图振幅](opposite.md#有限图上扣掉未穿过标记的开迹)，正给 $K'_{yz}K'_{zy}$。另一项同理。

## 把一枚闭圈先删

以 $\nu_{yy}$ 表初图上从 $y$ 至 $y$ 的根闭迹，质量一。令 $K^\circ$ 为只删去这条根闭迹后的核，$T_z^\circ$ 只读这条根闭迹。交换删路顺序，有
$$
     2 E_{ab}\left[T_x K'_{yz}K'_{zy}\right]
           =2\int T_z^\circ K^\circ_{ax}K^\circ_{xb}\,d\nu_{yy}.
                                                                    \tag{3}
$$
事实上 $K'_{yz}K'_{zy}$ 是末图上从 $y$ 到 $y$ 根闭迹在 $z$ 的时间积分的两倍。先读根闭迹再开 $a\to b$，保留两处绝对时间，配分比与逐点时间积分可交换，再用一次[一访式 (3)](../separated/erasure.md#有向二点核的微分)即得。以下对 (3) 只需下界。

把三个标记限制在互有正间隔的固定小盒 $D_x,D_y,D_z$。用非负连续端窗且支撑与这些盒分离。置 $N=R^3,\ X=X_R,\ d=X/N$。对 $y\in R D_y$，取有限测度
$$
         d\lambda_y=\frac1{dX}\sum_{z\in R D_z} T_z^\circ\,d\nu_{yy}.
$$
其质量一致有界，且
$$
        \int\left(\frac1X\sum_{z\in R D_z}T_z^\circ\right)^2
                      d\nu_{yy}\lesssim d .                         \tag{4}
$$
第一句用 $\int T_z^\circ\,d\nu_{yy}=G_{yz}^2/2$。第二句由[二访式 (2)](../recurrent/clock.md#对称部分)，外端窗取单点 $y$，两处访问为 $z,w$，上界至多 $G_{yz}G_{zw}G_{wy}$，对 $z,w$ 求和即可。

给定有界非负端窗 $g$，使用格点采样。令
$$
  U_{xy}=\frac{K^\circ_{xg}-G_{xg}}X,\qquad
  \widetilde U_{xy}=\frac{K^\circ_{fx}-G_{fx}}X .
$$
在 $x\in R D_x,y\in R D_y$ 上
$$
  \frac1{N^2}\sum_{x,y}\int(U_{xy}^2+\widetilde U_{xy}^2)\,d\nu_{yy}
             \le C d\,\frac{\sum_{x,y}(W_{yx;gg}+W_{yx;ff})}
                                  {N^2 X^2}=o(d).                   \tag{5}
$$
这是[删路行平方 (1)](../separated/terminal.md#精确均值和平方)，其中 $G_{xy}=O(d)$，根闭迹反向可转置。非负四点缺损的总和由 Wick 假设控制。结合 (4) 用 Cauchy，得
$$
      \frac1{N^2}\sum_{x,y}\int (|U_{xy}|+|\widetilde U_{xy}|)
                                                  \,d\lambda_y=o(1).
$$
因此 (3) 两行的乘积在所需测度下可用原图两行作渐近下界。只须截去高于原图的部分，原图两行除以 $X$ 有统一上界。这一步允许在 $x,y,z$ 处各乘有界非负测试。

按 (1) 的单位，式 (2) 中 $2E_{ab}T_x K'_{yz}K'_{zy}$ 的极限下界密度遂为
$$
                     F(x)J(x)c_{yz}^2 .
$$
确实对两端求和后 (3) 除以 $N X^4$，对 $z$ 使用 $\int T_z^\circ\,d\nu_{yy}=G_{yz}^2/2$。另一项交换 $x,z$。这两项正是 (2) 左边两个复 Wick 和乘积中的同端项。扣掉后只剩
$$
                 [F(x)J(z)+F(z)J(x)]\,c_{xy}c_{yz}.
$$
故 $8\int [I(dx\,dy\,dz)+I(dz\,dy\,dx)]\,d\mu$ 至多为此密度，用非负性和时标无原子传上界。先在全部外端、标记互离的小盒中读，再用端点和 $L$ 无对角质量撤去分离。三种中点分别有此上界，而三者之和由[三次无序占据 (2)](opentime.md#任意胞宽的占据下尾)恰等于三个上界的和。故逐一取等。

## 用另一层的单标记区分方向

令 $D_1(x,y)$ 为第一层有序两标之差。第二层在 $z$ 的总时间记作 $T_z^{(2)}$，上标标识层号。由[固定重数的中段反向](openword.md#四标式)及[单点拆开 (1)](../recurrent/shared.md#两种路径的条件投影)，
$$
 \begin{aligned}
  8E_{ab}[D_1(x,y)T_z^{(2)}]
       =\sum_{s=\pm1}s\,C(a-z+s(y-x))\, C(b-z-s(y-x)).
                                                                  \tag{6}
 \end{aligned}
$$
第二层取的是 $a+b-2z$ 的定向，故两物理荷中的 $s$ 相反。

说明 (6) 的一致可积性。仍限 $x,y$ 在两只分离的宏观盒 $B,C$，端点及标记和按上述定标。以 $S_\ell(U)$ 表第 $\ell$ 层实际占据 $U$ 的定标时间，$S_\ell=S_\ell(V)$。给定重数及端点，记
$$
            U_m=E[S_1(B) S_1(C)\mid m].
$$
有 $\int U_m^2\,d\mu_R\le C_{B,C}$。确实平方可用两层的乘积。每一层对两标给定次序后，用[反转中段的正上界](opposite.md#有限图上扣掉未穿过标记的开迹)，即 (1) 右边不扣末图项，四种次序分别如此。未删图的两份磁配对中，$B$ 内两枚只能在一份中异号，$C$ 同理。因此本盒内收缩只付一条 $G$ 的行和，另一份的配对横跨两盒或接端点。即使两层在同一点取标记仍按各自的层编号，所用正上界不需层间互异。两端求和后每端也只付行和，便得该界。

由[二阶一致可积](../separated/chronology.md#有序两标的极限)，两层 $S_\ell^2$ 一致可积。条件于 $m$ 后层间独立，所以
$$
 \begin{aligned}
  &\int S_1(B)S_1(C) S_2 \mathbf1_{\{S_2>K\}}\,d\mu_R\\
      &\qquad\le \|U_m\|_2
                \left(\int S_2^2\mathbf1_{\{S_2>K\}}\,d\mu_R\right)^{1/2}.
 \end{aligned}
$$
在剩下部分只需用 $K S_1^2$ 控制。故 (6) 在所用小盒上可传聚点，$T_z^{(2)}$ 的位置边缘在极限中是同一 $L$。

把 (6) 右端的两个四点都换为 Wick 式。求两端窗以后，极限密度是
$$
 \begin{aligned}
     &[F(z)c_{xy}+F(x)c_{yz}]\,[J(z)c_{xy}+J(y)c_{xz}]\\
       &\quad-[F(z)c_{xy}+F(y)c_{xz}]\,[J(z)c_{xy}+J(x)c_{yz}].
 \end{aligned}
$$
展开恰是 (1) 所示六个有向链各乘八，再乘 $x$ 先于 $y$ 取正、后于 $y$ 取负的次序符号之和。故三对位置的次序符号期望都与 (1) 相符。在三类反向配对上取代表 $xyz,xzy,yxz$，读 $xy,yz,xz$ 的符号向量分别为 $(1,1,1),(1,-1,1),(-1,1,1)$，线性独立。结合已得的反向配对总和，唯一确定六个有向链各自的权，得到 (1)。
