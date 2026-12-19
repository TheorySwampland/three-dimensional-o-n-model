# 三端联合密度的一致展开

取有限铁磁零场自由 $O(N)$ 球面图，$N\ge5$，标记互异三点 $u,v,w$，以下也用这三个字母表示相应单位自旋。设
$$
 t=u\cdot v,\quad r=u\cdot w,\quad s=v\cdot w,
 \quad p=g_{uw},\quad q=g_{vw},\quad \epsilon=p+q .
$$
三端相对独立球面均匀概率的密度写为 $K(t,r,s)$，前两端的边缘密度写为 $k(t)$。记 $m(u,v)=\mathbb E[w\mid u,v]$。当 $\epsilon$ 小于只依赖 $N$ 的正常数时，全部方向上一致有
$$
 \boxed{
 |K(t,r,s)-k(t)[1+N w\cdot m(u,v)]|
 \le C_N\epsilon^2 k(|t|).
 }                                                                    \tag{1}
$$
前两端本身的相关强度不受限制。特别地，积分后的误差至多 $2C_N\epsilon^2$，因为 $\int k(|t|)\,d\nu_N(t)\le2$。当 $t\ge0$ 时，给定前两端的条件密度相对均匀测度，扣掉常数与一次球谐后的余项一致为 $O_N(\epsilon^2)$。

## 常数项的下界

对三端之外的点用[球面配对](../../os/vector/cluster.md#振幅单调差与正链权)，$K$ 是三个变量的非负系数幂级数。先设 $0\le t<1$。取正交轴 $e=u$ 和 $f=(v-tu)/\sqrt{1-t^2}$。记 $X=e\cdot w,Y=f\cdot w$，则
$$
 F(X,Y)=K(t,X,t X+\sqrt{1-t^2}Y)
$$
仍有非负幂系数。以下 $\int$ 为 $w$ 的均匀积分。由[两端均值](angle.md#两个方向的均值)，$m=x(t)u+y(t)v$，$x,y$ 非负不增。由[正交端点估计](two-pin.md#只剩正交两端的一个混合响应)式 (8) 后的推论有 $x(0)\le C_N p,y(0)\le C_N q$。故
$$
 0\le\int XF,\ \int YF\le C_N\epsilon k(t).                          \tag{2}
$$

在开圆盘内 $F$ 对 $X,Y$ 分别不减。确实，外部三个固定方向线性无关。设内部场为 $A_i u+B_i v+C_i w$，各系数非负。沿垂直于三方向的单位向量 $Z$ 所给的横向二点矩阵 $T_{ij}$ 逐项非负。由[旋转恒等式](angle.md#两个方向的均值)，内部均值为 $(TA)_i u+(TB)_i v+(TC)_i w$。因此
$$
 \partial_r\log K=J_{uw}+C^{\mathsf T}T A\ge0,\qquad
 \partial_s\log K=J_{vw}+C^{\mathsf T}T B\ge0 ,
$$
这就给出所需的两个坐标的单调性。

现证明
$$
 k(t)-F(0,0)\le C_N\int (X+Y) F .                                    \tag{3}
$$
只需处理 $F$ 的偶偶次单项式，因其余项的积分为零。对 $X^iY^j$ 中 $i\ge j$、$i\ge2$ 者，乘 $X^2$ 后的积分比为 $(i+1)/(N+i+j)\ge1/(N+2)$。故这些项的积分总和至多
$$
 (N+2)\int X^2 [F(X,Y)-F(0,Y)]
 \le (N+2)\int XF(X,Y).
$$
最后一步将 $X$ 与 $-X$ 配对，使用 $F(-|X|,Y)\le F(0,Y)\le F(|X|,Y)$ 和 $X^2\le|X|$。其余非常数偶偶项改用 $Y$。由 (2)、(3)，$F(0,0)\ge k(t)/2$。

## 正向射线的切线

取 $a,b\ge0$ 且 $a^2+b^2=1$。令 $d=ae+bf$、$h=-be+af$，让 $w$ 保持垂直于 $h$ 并与 $d$ 成夹角 $\arccos z$，则
$$
 H(z)=F(az,bz)
$$
对数凹。为说明这一点，将内部场写为
$$
 L_i d + D_i h + C_i w .
$$
这里 $L_i=A_i a+B_i(ta+\sqrt{1-t^2} b)\ge0$，$D_i$ 可变号。内部均值为 $\alpha_i d+\eta_i h+\gamma_i w$，其中 $\alpha=T L,\eta=T D,\gamma=T C$。因 $N\ge5$，有两个未受场方向，故[共同横向比较](../../ising-ii/lorentz.md#共同余维二时的全矩阵上界)给出均值关于夹角的导数模至多为 $\gamma_i$。如[两端角核式 (4)](angle.md)，以撇号表 $z$ 导数，有
$$
 (\alpha_i')^2+(\gamma_i')^2+2z\alpha_i'\gamma_i'
       +(\eta_i')^2+2\gamma_i\alpha_i'\le0 .
$$
所以 $\alpha_i'\le0$，而 $(\log H)'$ 为直接边的常数项加 $C^{\mathsf T}\alpha$，证得对数凹。

非负幂系数及 (2) 给出
$$
 F_X(0,0)\le N\int XF,\qquad F_Y(0,0)\le N\int YF .
$$
由 (3) 后的下界，$0\le H'(0)/H(0)\le C_N\epsilon$。在 $z=1$ 使用对数凹切线，
$$
 0\le H(1)-H(0)-H'(0)\le C_N\epsilon^2 k(t).
$$
这控制 $F$ 的全部二次及以上项在正象限单位圆周的和。非负幂系数使结论对整个闭圆盘上的余项绝对值成立。

## 全部夹角

记 $K_{\ge2}$ 为按 $r,s$ 总次数保留至少二次的幂级数。当 $t\ge0$ 时，刚证明了 $|K_{\ge2}(t,r,s)|\le C_N\epsilon^2 k(t)$。当 $t<0$ 时，非负幂系数给
$$
 |K_{\ge2}(t,r,s)|\le K_{\ge2}(|t|,|r|,|s|)\le C_N\epsilon^2 k(|t|).
$$
绝对值三元组仍是三个球面方向的内积，因为 Gram 行列式 $1+2trs-t^2-r^2-s^2$ 只会增大。端点由连续性处理。

最后 $K-K_{\ge2}$ 对 $w$ 为仿射函数，而球面上投影到常数与线性函数之和的算子为
$$
 (P\varphi)(w)=\int\varphi(z)(1+N w\cdot z)\,dz ,
$$
其中 $dz$ 是均匀概率。其一致范数至多 $1+N$。故 $(I-P)K=(I-P)K_{\ge2}$，即为 (1)。

## 分别保留两条边的大小

同一证明还有较细的方向估计，
$$
 |K_{\ge2}(t,r,s)|\le C_N k(|t|)(p|r|+q|s|)^2.                          \tag{4}
$$
先设 $t,r,s\ge0$ 且 $t<1$。沿射线 $H(z)=K(t,zr,zs)$ 取 $0\le z\le1$。在前述对数凹证明中，可取 $d$ 为 $w$ 到 $u,v$ 平面投影的单位方向，$h$ 为平面中垂直于 $d$ 的单位向量。若投影为零则 (4) 显然。现在 $d$ 在 $e,f$ 基中的第二系数可以为负，但 $u\cdot d,v\cdot d$ 均非负，所以 $L_i\ge0$。自变量只需再乘投影长度，因此对数凹仍成立。

另一方面，将 $wK(t,r,s)$ 对 $w$ 积分。按球面偶矩配对，自由向量指标连到 $u$ 或 $v$，余下的配对只给 $1$ 或 $t$。逐项均非负，保留 $K$ 的线性部分，并利用 $u,v$ 线性无关，得
$$
 K_r(t,0,0)\le N k(t)x(t)\le C_N k(t)p,\qquad
 K_s(t,0,0)\le N k(t)y(t)\le C_N k(t)q.
$$
故 $H'(0)/H(0)\le C_N(pr+qs)$。在 $z=1$ 使用切线，再用绝对值三元组及连续性，得 (4)。在 (4) 中同时缩小 $r,s$，除以尺度的平方后取极限，对任意 $t\in(-1,1)$ 可得到
$$
 |K_{rr}(t,0,0)|\le C_N k(|t|)p^2,\quad
 |K_{rs}(t,0,0)|\le C_N k(|t|)pq,\quad
 |K_{ss}(t,0,0)|\le C_N k(|t|)q^2 .
$$
混合项在 $|t|$ 处利用非负幂系数并取 $r:s=q:p$，零系数情形取极限即可。

## 有界读数

任取单位球面上有界函数 $B$，满足 $\int B(w)\,dw=0$ 及 $\int w B(w)\,dw=0$。另取两个球面方向上的任意联合有界函数 $A$。由 (1) 有
$$
 |\operatorname{Cov}(A(u,v),B(w))|
 \le C_N\|A\|_\infty\|B\|_\infty (g_{uw}+g_{vw})^2 .
$$
这里无需小量假设，因为大于固定阈值时可直接用一致范数。对偶函数 $B$ 只须先减去球面均值。该结论是一个端点对两个端点的估计，没有处理任意两对不同端点的标量协方差。
