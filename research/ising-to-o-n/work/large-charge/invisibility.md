# 首达时刻整条层带的任意阶荷矩

三维最近邻铁磁 XY，纵场 $h>0$，令 $M=M(h)$ 为全格自由极限的磁化，$m=m_T(h)$ 为横向二点核的轴向指数质量。写 $z_x=e^{\mathrm i\theta_x}$、$X_x=\cos\theta_x$、$Y_x=\sin\theta_x$。记 $H=(hM)^{-1/3}$。以下在有限自由盒上从原点运行[有标记的吸收过程](clock.md)，到达第 $t$ 层时读出首达点 $i$ 和当时的径向参数 $p$，不取该点的新标记。尚未到达即停止的样本不计。在 $x_1\ge t$ 的整个前方有 $p_x=1$。

## 整带比较

令 $S=\{x:|x_1-t|\le b\}$ 与有限盒取交。给任意 $v_x\ge0$，支撑在 $S$，对有序带号格点列 $J=((x_1,\sigma_1),\ldots,(x_k,\sigma_k))$，$\sigma_l=\pm1$，定义
$$
 w_v(J)=\frac1{k!}\prod_{l=1}^k\frac{v_{x_l}}2,\qquad
 F_J(p)=\prod_{l=1}^k p_{x_l}z_{x_l}^{\sigma_l}.
$$
允许重复格点和空列。下标 $p$ 表示普通边为 $\beta p_x p_y$、场为 $hp_x$ 的期望，$\mathbf1$ 表示同一有限盒未削弱时的参数。写
$$
 U_J=\langle F_J(\mathbf1)\rangle_{\mathbf1},\qquad
 V_J=\langle F_J(p)\rangle_p,\qquad
 W_J=\frac{\langle z_i F_J(p)\rangle_p}{\langle z_i\rangle_p}.
$$
三个读数逐项非负。定义
$$
 \mathcal E_v=
 \frac{\sum_J w_v(J)(|U_J-V_J|+|U_J-W_J|)}
      {\sum_J w_v(J)U_J}.
$$

固定 $h,b$，$b$ 为非负整数且 $m(b+1)\le1$。对任意 $B>0$，
$$
 \boxed{\quad
 \limsup_{t\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \mathbb E\!\left[\sup_{0\le v\le Bh\mathbf1_S}\mathcal E_v
           \ \middle|\ \text{首达第 }t\text{ 层}\right]
       \le C B m(b+1).
 \quad}                                                              \tag{1}
$$
这里的条件只要求路径在停止前或恰好停止时到达该层。常数与横向面积、$B,h,b$ 无关。尤其将 $w_v U$ 和 $w_v W$ 各自归一化为概率后，两者的全变差距离至多为 $\mathcal E_v$。这是实场 $h$ 之外追加的场腿的完整有向列表律，包括任意大的总腿数。即使层带横向面积先趋于无穷，所付代价也只按厚度计。

## 两个有限图计算

置 $R_p(v)=\langle e^{\sum v_xp_x X_x}\rangle_p$。由展开，
$$
 \sum_J w_v U_J=R_{\mathbf1}(v),\qquad
 \sum_J w_v V_J=R_p(v),\qquad
 \sum_J w_v W_J=R_p(v)\frac{m_{p,h+v}(i)}{m_{p,h}(i)},
$$
其中 $m_{p,a}(i)$ 表示场 $p_xa_x$ 下的磁化。Ginibre 比较给出 $V_J\le U_J$ 与末项的磁化比至少为一。令
$$
 d_p(v)=1-R_p(v)/R_{\mathbf1}(v)\in[0,1].
$$
因 $\partial_{v_x}\log(R_{\mathbf1}/R_p)=m_{\mathbf1,h+v}(x)-p_x m_{p,h+v}(x)\ge0$，它随 $v$ 增大，随 $p$ 降低而增大。

给定首达状态，后续终点 $Z$ 的条件律为
$\pi_p(x)=h p_x K_p(i,x)/m_{p,h}(i)$，$K_p(i,x)=\langle Y_iY_x\rangle_p$。把[实场单腿抽取 (4)](fieldpair.md)用于带额外正腿 $i$ 的插入，得
$$
 (W_J-U_J)_+\le
 \frac{2}{m_{p,h}(i)}\sum_{l:\sigma_l=-1}p_{x_l}K_p(i,x_l)
                   V_{J\setminus l}.
$$
实际提出的是 $V_J$，然后才用 $V_J\le U_J$。乘权求和时，负腿的位置选择抵消 $k!$ 中的 $k$，其权中的 $1/2$ 抵消上式的二。故
$$
 \sum_J w_v (W_J-U_J)_+\le R_p(v)\sum_x\pi_p(x)v_x/h .
$$
结合三项总质量，
$$
 \sup_{0\le v\le Bh\mathbf1_S}\mathcal E_v
       \le2 d_p(Bh\mathbf1_S)+2B\pi_p(S).                            \tag{2}
$$
特别地，无须对 $W_J-U_J$ 逐个判定符号，也没有把两个相反的根荷平均。

从原点运行到底，记最终参数为 $p^*$。对预先固定的 $v=Bh\mathbf1_S$，[整段损失 (7) 之前的恒等式](loss.md)给
$$
 1\le \mathbb E[(1+B\mathbf1_{Z\in S})(1-d_{p^*}(v))],
 \qquad \mathbb E d_{p^*}(v)\le B\Pr(Z\in S).
$$
在首达事件 $E$ 上有 $p^*\le p$，故
$\mathbb E[\mathbf1_E d_p(v)]\le B\Pr(Z\in S)$。同样由条件终点律，
$\mathbb E[\mathbf1_E\pi_p(S)]\le\Pr(Z\in S)$。于是 (2) 在 $E$ 上的条件均值至多为
$$
          4B\Pr(Z\in S)/\Pr(Z_1\ge t),
$$
这里用了最近邻性。先在固定 $h,t,b$ 下送自由盒穷竭，终点分布由[吸收尾界](absorption.md)收敛。全格右尾 $P(t)=\Pr(Z_1\ge t)$ 是 $e^{-tE'}$ 的正混合，谱的本性下确界为 $m$，故 $P(t+1)/P(t)\to e^{-m}$。再送 $t\to\infty$，概率比趋于
$e^{mb}-e^{-m(b+1)}\le C m(b+1)$。这就证明 (1)。

## 局部扰动可同时变号

对任意 $D\subset S$，$|D|\le A H^3$，允许 $D$ 依历史选择。对 $v=h\mathbf1_D$，用磁化单调性和 $M(2h)\le2M(h)$ 得
$\log R_{\mathbf1}(v)\le h|D| M(2h)\le2A$。故 (1) 还给出
$$
 \limsup_{t\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \mathbb E\left[\sup_{D}\sum_J w_{h\mathbf1_D}(J)
       (|U_J-V_J|+|U_J-W_J|)\mid E\right]\le C e^{2A}m(b+1).          \tag{3}
$$
由绝对值求和，这同时控制所有复系数 $|c_x^\pm|\le h/2$ 时
$$
 \left|\left\langle e^{\sum_{x\in D}(c_x^+z_x+c_x^-\bar z_x)}\right\rangle_{\mathbf1}
 -\frac{\left\langle z_i e^{\sum_{x\in D}p_x(c_x^+z_x+c_x^-\bar z_x)}\right\rangle_p}
        {m_{p,h}(i)}\right|
$$
以及去掉根腿及其分母的版本。特别取 $c_x^+=c_x^-=-h/2$，即在 $D$ 中撤去全部实场。这一个特例可把 $D$ 放大到整带而去掉体积代价。事实上按横向核随场下降及 Ward 等式，
$$
 m_{p,h\mathbf1_{S^c}}(i)\ge\sum_{x\notin S} K_p(i,x)p_x h
       = m_{p,h}(i)(1-\pi_p(S)).
$$
因而对任意在带内取值于 $[0,h]$、带外为 $h$ 的场 $a$，
$$
 \boxed{\quad
 \limsup_{t\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \mathbb E\left[\sup_a
   \left|1-\frac{m_{p,a}(i)}{m_{p,h}(i)}\right|\mid E\right]
      \le C m(b+1).
 \quad}                                                              \tag{4}
$$
这里保留分母中的实际磁化，允许它任意小。

应用到 $\beta=\beta_\chi$。若 $mH\to0$，令 $b=\lfloor\sqrt{H/m}\rfloor$，则 $b/H\to\infty$。在 (1) 中 $B$ 可随场趋于无穷，只须 $B\sqrt{mH}\to0$。在 (3) 中取 $A=c\log(1/(mH))$，$0<c<1/4$，右端仍趋零。先逐个场取足够远层，再取足够大的有限盒。由 Markov 不等式和[首达检测](detector.md)的同一事件选择，可在同一记录上保留该文的局域稀疏性和这里的结论。首达点离盒壁远于 $b$ 的限制由固定场下总步数的几何尾实现。故即使在首达附近半径为 $H$ 的固定倍数的盒内撤掉场，其根磁化的相对变化也趋零，同时含根与不含根的整组局部荷矩在 (3) 的加权意义下都逼近未削弱图。

(1)–(4) 本身适用于任意固定正逆温度。临界性在将它们用于题设时通过[临界正场归约](length.md)进入。若 $Q=hM\xi^3$ 一致有界而 $\mathcal T_R$ 无界，在纪录上选 $m=c_*/R$ 则 $\mathcal T_R\le C Q^{2/3}/(mH)$，必有上述退化列。原来的[局域检测](detector.md)控制一个根到局域盒的二点和，(1) 还要求处在这类退化状态的整带背景在任意阶试验下几乎等于未削弱的背景。尚缺证明这与根的远程响应相矛盾。
