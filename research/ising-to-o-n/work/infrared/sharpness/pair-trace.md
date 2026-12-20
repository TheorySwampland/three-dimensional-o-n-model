# 任意两点场下的迹方差矩阵

取整数 $N=d+1\ge3$。有限零场铁磁单位球面图上固定两个不同点 $i,j$，边与其余图任意。加外场 $r e\cdot U$，其中
$$
        U=\alpha\sigma_i+\beta\sigma_j,\qquad
        \alpha,\beta\ge0,\quad\alpha+\beta=1,\quad |e|=1 .
$$
以 $\mathbb E_r$ 表示场后期望。

**定理。** 若 $r>0$，$\alpha\beta>0$，对任意非零实列 $(v_i,v_j)$，令 $S=v_i\sigma_i+v_j\sigma_j$，则
$$
          -\frac d{dr}\left[\mathbb E_r |S|^2-|\mathbb E_r S|^2\right]
                      >0 .                                             \tag{1}
$$
允许任意一个场权为零时，有非严格不等式。若 $\alpha>\beta$，则还有
$$
          \frac d{dr}\,e\cdot\mathbb E_r(\alpha\sigma_i-\beta\sigma_j)>0.
                                                                         \tag{2}
$$
这里不涉及其它点的测试列。取同样两点的场，两点内测试可任意改变相对符号。[纵向磁化凹性](pair-unequal.md)则直接控制了沿 $U$ 的三阶中心矩。在本页 (1) 中尚未加入[层次构造所需的平方修正](../../dimer-hit/cubic/hierarchy.md#构造与结论)。

## 单点曲线

记 $F_N(x)$ 为均匀单位球面单点在向量场 $x e$ 下的配分，$M_N=F_N'/F_N$。设
$$
             D(t)=\frac{\sqrt t}{M_N(\sqrt t)},\qquad
             Y(t)=\frac{t}{D(t)},\qquad t\ge0 .
$$
由幂级数或[单点递推](parallel-edge.md#角核的条件)，
$$
       D(t)=\frac{N F_N(\sqrt t)}{F_{N+2}(\sqrt t)}
                = N+\sqrt t M_{N+2}(\sqrt t),\qquad
                    2tD'=t+ND-D^2.                                   \tag{3}
$$
$D$ 与 $Y$ 均严格增、凹，且 $D'''\ge0$。这是因为 $M_k(\sqrt t)/\sqrt t$ 都是正项 $(t+c)^{-1}$ 的正组合的极限，可用同一单点递推或[单点极点展开](../../dimer-hit/cubic/balance.md#单点的极点展开)。还需要
$$
                         g(t)=t-D(t)(D(t)-d)\quad\text{严格增}.       \tag{4}
$$
事实上 $D(D-d)>t$ 由 $M_N'>0$ 及单点方程 $M_N'=1-M_N^2-d M_N/x$ 得到。由 (3)，
$$
                g'=1+(d-2D)D'=D'+2tD'' .
$$
在零点 $g'=1/(d+3)>0$。若发生首次零点，则该点有
$$
            g''=-2(D')^2+\frac1{2t}>0
$$
因为 $D'=1/(2D-d)$ 且 $(2D-d)^2>4t$。这证明 (4)。

## 两种长度律

以下先设两权均正。记
$$
  V=\alpha\sigma_i-\beta\sigma_j,\quad
  \rho=\alpha-\beta,\quad c=\rho^2,\quad s=|U|^2,\quad t=r^2 s .
$$
如[移动区间证明](pair-unequal.md#移动长度区间)，给定 $s$ 时 $U$ 在零场有均匀方向，且 $U\cdot V=\rho$，$|V|^2=1+c-s$。零场 $s$ 律为
$$
      \pi(ds)=\mathrm{const}\,[(s-c)(1-s)]^{d/2-1} K(s)\,ds ,
                                    \qquad c<s<1 .
$$
将 $\pi$ 乘 $F_N(\sqrt t)$ 再归一化得到实际场后长度律，记为 $\nu$。再把 $\pi$ 乘 $F_{N+2}(\sqrt t)$ 后归一化得到辅助长度律 $\mu$。定义
$$
 \begin{aligned}
  A&=E_\mu D,\qquad u=E_\mu t,\qquad S_2=\operatorname{Var}_\mu t,\\
  y&=r\, e\cdot\mathbb E_r U,\qquad a=r^2/A,\qquad
       l=A-d-y,\qquad n=\frac{r^2\operatorname{Var}_r(e\cdot U)}{y},\\
  w&=\frac{A S_2}{u^2},\qquad b=y\,\frac{\operatorname{Cov}_\mu(t,D)}{S_2},
                         \qquad m=\frac{\rho a}{y}.
 \end{aligned}
$$
这些量中 $y,b,w$ 严格正。恒等式 (3) 意味着 $d\nu/d\mu=D/A$，从而
$$
 \begin{gathered}
      y=E_\nu Y=u/A,\qquad r e\cdot\mathbb E_r V=\rho a,\qquad
       r^2\frac d{dr}(e\cdot\mathbb E_r V)=\rho a l,\\
            n=l+wb,\qquad
       P:=r^3\frac d{dr}E_\nu s
                =\operatorname{Cov}_\nu(t,Y)=y^2 w(1-b)>0 .         \tag{5}
 \end{gathered}
$$
第一行关于 $V$ 的均值用 $\mathbb E[V\mid U]=(\rho/s)U$。关于它的导数用
$r^2\mathbb E_r[(e\cdot U)^2\mid s]=t-dY(t)$，这是固定长度的球面分部积分。于是 $r^2\operatorname{Var}_r(e\cdot U)=E_\nu t-dy-y^2$，而 $E_\nu t=u+\operatorname{Cov}_\mu(t,D)/A$，证明 $n$ 的式子。再用 $E_\nu(tY)=E_\mu(t^2)/A$ 给出 $P$，最后的严格性用 $Y$ 严增。因此 $b<1$。

## 一个方差和一个偏度界

有
$$
                   m^2\le 1-w,\qquad E_\mu(t-u)^3\le0 .              \tag{6}
$$
写 $s_0=(1+c)/2,\ z=E_\mu s,\ \gamma=z-s_0\ge0$，
$W=(s-c)(1-s)$。记 $H$ 为 $K(s)F_{N+2}(r\sqrt s)$ 的对数导数。它非负、递减、凸，$WH$ 凹。事实上角核关于 $s-c$ 可由负实根多项式逼近，单点配分也有相同性质。对每一项 $1/(s-c+p), p>0$ 即可检验，参见[角核](stein-angle.md#角核)。记 $\sigma^2=\operatorname{Var}_\mu s$。角权的对数凹性和[同均值的指数比较](../../longitudinal-zero/terminal.md#球谐的维数移动)给出
$$
     (d+1)\sigma^2\le(z-c)(1-z),\qquad
                              E_\mu W\ge d\sigma^2 .
$$
这里只用零次和二次矩，换元 $x=(s-s_0)/(1-s_0)$ 后是球面第一坐标的指数倾斜比较。

分部积分得 $d\gamma=E_\mu WH$。按 $W$ 重权使 $s$ 均值不增，因为关于 $s_0$ 先固定偏差的绝对值时，条件平均偏差随绝对值不减，而 $W$ 不增。于是 Jensen 不等式及 (3) 给
$$
    d\gamma\ge E_\mu W\,H(z),\qquad
    2z H(z)\ge D(r^2z)-N\ge A-N.
$$
故
$$
      z^2-c=\sigma^2+E_\mu W+2z\gamma
              \ge\sigma^2+\frac{A-1}{d} E_\mu W\ge A\sigma^2 .
$$
由 $m=\rho/z$ 得到 (6) 第一式。

记 $X=s-z$，$M_3=E_\mu X^3$。同一分部积分给
$$
 \operatorname{Cov}_\mu(X,WH)=d\sigma^2-E_\mu W,\qquad
 \operatorname{Cov}_\mu(X^2,WH)=(d+2)M_3+4\gamma\sigma^2.
$$
二次多项式 $X^2-(M_3/\sigma^2)X-\sigma^2$ 与一次以下的多项式正交。其与凹函数 $WH$ 的积分非正，只需在两根处扣除线性插值。两根都在支撑内部，否则不可能与常数及一次式正交。代入得
$$
              (2+E_\mu W/\sigma^2) M_3\le -4\gamma\sigma^2 .
$$
这给出 (6) 第二式。

## 差窗口的磁化

证明
$$
                              l>0 .                                  \tag{7}
$$
固定 $y$，改用两个独立单点、等权 $1/2$，并将场强改为 $r_0$ 匹配 $y$。有 $r_0\ge r$。事实上在场强 $r$ 比较，$t$ 的原长度律 $\nu$ 相对独立等权时只多出归一化常数及
$$
                 \mathbf1_{\{t>r^2 c\}} (1-r^2 c/t)^{d/2-1} K(t/r^2),
$$
这是不减函数，故 $E_\nu Y$ 不降。在独立等权律 $y=r_0 M_N(r_0/2)$ 严增且无界，从而存在所需 $r_0$。

在匹配后比较两种 $t$ 律。原密度相对独立等权密度的比，在共同支撑上正比于
$$
       (1-r^2c/t)^{d/2-1}
          \left(\frac{r^2-t}{r_0^2-t}\right)^{d/2-1} K(t/r^2) ,
$$
是对数凹的。故以原减替代，密度差至多变号两次，且有两次时为 $-,+,-$。因总质量及 $E Y$ 相等，除恒等外恰有两次。$1/D$ 是 $Y$ 的凸函数。具体地，令 $t$ 遍历任意三个递增正数，则列 $(1,Y,1/D)$ 的行列式为正。三列同乘 $F_N(\sqrt t)=\sum b_k t^k$ 后，系数除以 $b_k>0$ 分别为
$$
                         1,\quad 2k,\quad 1/(N+2k).
$$
最后一列是第二列的严格凸函数，故同[条件矩的行列式](pair-ghs.md#匹配两个矩)作正项展开即可。比较积分得到 $1/A=E_\nu(1/D)\le1/A_0$，下标零指替代律。于是 $l\ge l_0$。

令 $x=r_0/2,\ M=M_N(x)$。独立等权时
$$
              A_0=\frac2{M'+M/x},\qquad y=2xM .
$$
为核对第一式，由球面偶矩比较
$F_{N+2}(v)=N\int_0^1 h^{N-1}F_N(hv)\,dh$，故
$$
          A_0^{-1}=\int_0^1 h^{N-1}
                           \frac{F_N(xh)^2}{F_N(x)^2}\,dh.
$$
右侧等于 $(M'+M/x)/2$。把两边乘 $x^N F_N(x)^2$ 后微分，利用 $M'=1-d M/x-M^2$，两边均给 $x^{N-1}F_N(x)^2$，且零点值相同。

最后验证 $(d+2xM)(M'+M/x)<2$。置 $p=xM,\ R=x^2$，则 $\dot p=R-(d-1+p)p$，这里点为 $x\partial_x$。置
$$
          H_0=(d+2p)(R-(d-1+p)p)/R .
$$
小场时 $H_0\to2d/(d+1)<2$。若 $d>2$ 且 $H_0=2$，代入
$R=(d+2p)(d-1+p)p/(d+2p-2)$ 得
$$
       \dot H_0=-\frac{2d(d-2)}{(d+2p)(d+2p-2)}<0 ,
$$
排除首次接触。$d=2$ 时 $M=\coth x-1/x$，故 $R<(1+p)^2$，直接给 $H_0<2$。这证明 $l_0>0$、(7) 及 (2)。若 $\beta=0$，(2) 是单点均值的严格递增。

## 两个斜率估计

记 $t_*$ 为 $Y(t_*)=y$ 的唯一解，$n_*$ 为在该固定长度上的单点量 $r^2\operatorname{Var}(e\cdot U)/y$。也就是
$$
                n_*=D(t_*)-d-y .
$$
由凹性 $E_\nu t\ge t_*$，而 $A\le D(u)$ 给 $Y(u)\le y$，故 $u\le t_*$。因此
$$
                      n\ge n_*,\qquad b\ge(1-n_*)/2 .                \tag{8}
$$
第二式用 $D'''\ge0$ 在 $u$ 处二阶 Taylor，余项乘 $(t-u)$ 后非负，(6) 又给 $D''(u)E_\mu(t-u)^3\ge0$。于是
$$
      b\ge yD'(u)\ge yD'(t_*)=(1-n_*)/2
$$
由 (3) 成立。

另一方向只需在 $b>1/2$ 时估计，结论是
$$
                         2b-1<b\sqrt w .                              \tag{9}
$$
以 $C=\operatorname{Cov}_\mu(t,D)$。由 (4)，
$$
 \begin{aligned}
  S_2&\ge(2A-d)C+E_\mu[(t-u)(D-A)^2]\\
     &\ge(2A-d)C+E_\mu[(t-u)(D-D(u))^2] .
 \end{aligned}
$$
第二行用 $D(u)\ge A$。若 $t<u$，由 (4) 得
$$
     D(u)-D(t)\le\frac{u-t}{D(u)+D(t)-d}
                         \le\frac{u-t}{A+1}.
$$
故末项不低于 $-E_\mu[(u-t)_+^3]/(A+1)^2$。

这里 $\mu$ 是对数凹的，因为 $d\ge2$ 且角权与单点配分对数凹。均值零、方差一的对数凹密度，正部三次矩至多为 $6/\exp(1)<9/4$。直接与密度 $\mathbf1_{x\ge-1} e^{-1-x}$ 比较即可。两密度之差在 $-1$ 左边非负，在右边由于对数凹性至多呈 $-,+,-$。质量及前两矩相等，故只要不同就有三次变号。函数 $x_+^3$ 的三阶差商非负，可在三处变号点上减去二次插值，得所求上界。适用于 $(u-t)/\sqrt{S_2}$。

除以 $C>0$ 再除以 $y$，由 $C=b S_2/y$ 得
$$
    2-\frac1b
       \le 2-\frac{2A-d}y+\frac{9}{4b}\frac{\sqrt{S_2}}{(A+1)^2}
       \le \frac92\frac{(A-2)\sqrt A}{(A+1)^2}\sqrt w<\sqrt w .
$$
因为 $y=A-d-l<A-2$，$\sqrt{S_2}=y\sqrt{Aw}$，还用到 $b>1/2$。最后那个仅含 $A$ 的乘子在 $A\ge2$ 时最大点为 $(9+\sqrt{73})/2$，代入小于一。于是得到 (9)。

## 矩阵

在 $(U,V)$ 基底，(1) 的矩阵乘 $r^3/y^2$ 后，根据 (5) 是
$$
               \begin{pmatrix}
                  2n-w(1-b)&m(l+n)\\
                  m(l+n)&w(1-b)+2m^2l
                \end{pmatrix}.
$$
右下角严格正。行列式用 $n=l+wb$ 展开为
$$
   w\big[2l(1-b)(1-m^2)+w((3b-1)(1-b)-m^2b^2)\big]
           \ge w^2\big[2l(1-b)+w b^2-(1-2b)^2\big],
$$
其中 (6)、(7) 给出不等号。$b>1/2$ 时 (9) 使方括号严格正。

若 $b\le1/2$，由 (8) 有 $n\ge1-2b$，由 (6) 有 $w\le1$，故 $l=n-wb\ge1-3b$。方括号改写为
$$
               (2-3b)l+b n-(1-2b)^2 .
$$
当 $1/3\le b\le1/2$，这至少为 $(2-3b)l+(1-2b)(3b-1)>0$。当 $0<b<1/3$，用 $l\ge1-3b$ 和 $n\ge1-2b$，下界是 $(1-b)(1-3b)>0$。证毕。两权有一个为零时直接取连续极限即可得到非严格号。
