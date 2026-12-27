# 仅有两根最强空轴时保留两处二荷

研究推导，待复核。[三条指定路](triangle.md)使用三根空轴。以下改为只有共同最强的 $X,Y$ 两根空轴，允许其它各轴的非负对角作用不超过该平面，平面外同向非负实场在坐标轴上。这样包括[真实易面模型](profile.md)的 $u=0,t=0$，无需 $q=0$。

用该页 $K,A_f,B,D,M,L,R$ 及 $T$，其中 $T$ 只读三条**指定连接**的配对权，每条按共同最强的单位色计，禁止接到真实场腿。没有第三根空轴时不能直接按三个实色乘积读取。记 $K_b=K(b,b)$。则
$$
        \boxed{\qquad
         B\, T\le C\left[L R+D K(f,b)K(g,b)+D B K_b\right].
                   \qquad}                                        \tag{1}
$$
最后一项会限制大外窗。若另有空轴 $W$ 且其耦合是最强键的 $e^{-\sigma_e}$ 倍，$\sigma_e\ge0$，还可使用下文 (3)–(4)，其中一条路可只读差值
$$
       K_b^\circ=K_b-E W_b^2
          =\Pi_{bb}\left[1-\exp\left(-\sum_{\omega}\sigma_e\right)\right]
                                                                    \tag{2}
$$
及相应的联合配对权。$\Pi_{bb}$ 是一条 $b,b$ 指定路的权，质量 $K_b$。三根完全相同的空轴时这两份误差都消失。

## 只用两轴

取[三角形的生成函数](triangle.md#三角形)，把三枚向量依次换为
$$
            u_1=(X+\mathrm iY)/\sqrt2,\qquad
            u_2=(X-\mathrm iY)/\sqrt2,\qquad u_3=\sqrt2 X .
$$
不同向量的双线性缩并均为一，前两个同类缩并为零，第三个同类缩并为二。生成函数 $F(-\mathrm i x,-\mathrm i z,-\mathrm i y)$ 仍是实稳定多项式紧一致极限。仍写 $F_{ij}(y)=[x^i z^j]F$，与前页的区别是各项不再是截断多项式。写 $D_0$ 为 $f,g$ 指定路一条、$b,b$ 指定路一条的质量。则
$$
 \begin{aligned}
      F_{11}(y)&= B+(M+D_0)y^2+\cdots ,\\
      F_{21}(y)&= L y+\cdots,\qquad F_{12}(y)=R y+\cdots,\\
      F_{22}(y)&= D/2+C_* y^2+\cdots,\qquad C_*\ge T .
 \end{aligned}
$$
系数非负。由[四点的两种配对](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)有
$$
                D_0\le 2 B K_b + 2K(f,b)K(g,b).
$$
具体地，$D_0=E X_fX_g Y_b^2$，由平面共同转动
$$
       E X_f X_g X_b^2=D_0+2M,\qquad
          \operatorname{Cov}(X_f X_g,Y_b^2)=D_0-B K_b .
$$
由 $M\le 2 K(f,b)K(g,b)$（对 $K(b,\cdot)^2-A_b$ 的非负二次型用 Cauchy），(1) 可从以下更准确的式子得到
$$
            B T\le C[L R + D(M+D_0)] .                            \tag{3}
$$

设 $\lambda=(M+D_0)/B$，$B>0,\lambda>0$，可先取连通图、严格正窗。$F_{11}(-\mathrm i t)/B$ 是若干 $(1-t^2/s_j)$ 的乘积极限，正根平方的倒数和为 $\lambda$，允许极限有高斯因子。对 $F_{21}(-\mathrm i t)/(-\mathrm i Lt)$ 与 $F_{12}(-\mathrm i t)/(-\mathrm i Rt)$，以及 $2 F_{22}(-\mathrm i t)/D$，有同样的乘积结论。由相邻列交错，前两者的正根倒数平方和至多为 $\lambda$，后一项除最小正根后的倒数平方和也至多为 $\lambda$。直接在稳定多项式逼近上按正根顺序做，再送极限即可。具体地，第一步增添原点一次根，非零正根各向外移，第二步移去原点根，至多多一枚较小的正根。

取 $s=t^2=1/(2\lambda)$，于是
$$
   B/2\le F_{11}(-\mathrm i t)\le B,\quad
   0\le F_{21}(-\mathrm i t)/(-\mathrm i t)\le L,\quad
   0\le F_{12}(-\mathrm i t)/(-\mathrm i t)\le R .
$$
令 $\xi$ 为 $F_{22}$ 第一正根的倒数平方。若 $\xi s>1$，则 $F_{22}(-\mathrm i t)\le-D(\xi s-1)/4$，因为其余因子的乘积至少为 $1-\lambda s=1/2$。利用前页 (4) 同一 Rayleigh 差即得 $B D(\xi s-1)\le 8s L R$。若 $\xi s\le1$，此不等式自动成立。因此
$$
              T\le C_*\le D(\xi+\lambda)/2
                       \le 4L R/B+\tfrac32D\lambda .
$$
真实有限图生成函数是指数型整函数，乘积也可直接沿实根逼近处理。这证明 (3)。

## 第三根较弱的空轴

将 $u_3$ 替换为 $\sqrt2(X+\mathrm i W)$。对一条指定 $b,b$ 连接，缩并因子从二变成 $2(1-\exp(-\sum_\omega\sigma_e))$，因为 $W$ 色有单独的步权。其它缩并均不变。背后的稳定逼近仍只需 $X$ 是最强轴，全部 $W$ 应用对角键。故 (3) 保持，其中
$$
    D_0= D_0^\circ
       = E X_f X_g(Y_b^2-W_b^2)
       = B K_b^\circ+\operatorname{Cov}(X_f X_g,Y_b^2-W_b^2)
       \ \ge0 .                                                    \tag{4}
$$
这里非负性来自逐路缩并，协方差的符号未定。以 $\sigma_e$ 的上界 $\sigma$ 乘该指定路的步数可给另一个上界。对完全相同的三根空轴，$D_0^\circ=0$，回到原无误差的三路情形。
