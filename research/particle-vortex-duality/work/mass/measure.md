# 单极热响应的弱电荷极限与定层总量

**研究推导，待复核。** 取[齐次热测度](../gauge/escape.md#作为正测度的热响应) $\mu_b=-d m_b$，$b\ne0$。按[实际热场公式 (1)](../gauge/scale.md#两次极限保留折点)，它由带荷与无荷的局部热场平均值之差先送窗、再送时间距离读出。下文保留这个次序，最后才改变物理电荷。

## 连续族

取[单极质量的校准](corridor.md#定标点单极的高度变换)，$t_e^\diamond$ 趋于 $4\kappa$。对任意 $z_e>0$ 满足 $z_e/e^4\to\infty$，令 $\varphi_e(t)=(t_e^\diamond-t)/z_e$。当 $e\downarrow0$ 时，
$$
   \boxed{\quad
      \frac{e^2}{E_b}\mu_b
               \ \longrightarrow\ \mathbf1_{t<4\kappa}\frac{dt}{4\kappa},
      \qquad
      \frac{e^2}{z_e E_b}(\varphi_e)_*\mu_b
               \ \longrightarrow\ \mathbf1_{u>0}\frac{du}{4\kappa}.
    \quad}                                                         \tag{1}
$$
均在各实紧段内对所有子区间、任意开闭端点及所有 $b\ne0$ 一致。于是对固定 $b$，原剂量测度 $e^2\mu_b$ 在深窗内给 $E_b/(4\kappa)$ 乘 Lebesgue 测度，校准点的这一级放大不留下原子。不据此断言各给定温度的普通导数收敛。

事实上对每个固定 $u>0$，[校准值以下的全荷公式](uniform.md#校准值以下)给
$$
          \frac{e^2 m_b(t_e^\diamond-z_e u)}{z_e E_b}
                         \longrightarrow \frac{u}{4\kappa}
$$
对 $b$ 一致，用 $E_b\ge c|b|$。负 $u$ 由[有序半轴](corridor.md#结论)给零。由单调性和有限网格，两侧热版本及其真正的左右极限都在各紧集上一致趋于 $u_+/(4\kappa)$。取差给 (1) 第二式，包括开闭端点。取 $z_e=1$ 即第一式。等价地，对任意固定 $K>1$，
$$
 \mu_b([t_e^\diamond-K z_e,t_e^\diamond-z_e))
     \sim \frac{(K-1) E_b z_e}{4\kappa e^2} .
$$
当 $z_e\asymp e^4$ 时仍需[原尺度的两面界](../gauge/scale.md#总量的两面界)，此处不把直线斜率外推到该窗口内。

## 给定层的整个热轴

在格距 $\epsilon$，$g=e\sqrt\epsilon$，用 $m_{b,N}=M_{b,N}/\epsilon$，令
$$
   u=\varphi_N(t)=\epsilon^2(1-t/(4\kappa)),\qquad
    H_b(u)=
      \begin{cases}
         u E_{\sqrt u,b},&u>0,\\
         0,&u\le0 .
       \end{cases}
$$
$E_{a,b}$ 是[格点平面试探能](mesh.md#格点变分数)。$H_b$ 连续非降，且 $H_b(+\infty)=2\pi^2|b|$。若细格反项 $\delta m=O(g^2)$，则 $g\to0$ 时，不论是否同时 $N\to\infty$，
$$
 \boxed{\quad
   \sup_{b\ne0,\ t\in\mathbb R}
      \frac{\big|e^2\epsilon^2m_{b,N}(t)-H_b(\varphi_N(t))\big|}{|b|}
                            \longrightarrow0 .
   \quad}                                                         \tag{2}
$$
这一步不需要先去格距。实际 $u_{\rm B}=u-\delta m/(4\kappa)$。在 $u\ge\eta>0$，由[偏粗格距的定量估计](mesh.md#偏粗格距的定量估计)和[单极读法](mesh.md#读出两种率)相对误差至多 $C_\eta g^2\log^4(2/g)$，直接比较能量系数即可换回 $u$。在 $u\le\eta$，只需质量序，左边的两项均不超过各自在 $\eta$ 处的上界，$H_b(\eta)\le C\eta |b|$。这也适用任一单侧版本。

故对 $\mu_{b,N}=-d m_{b,N}$，
$$
      \sup_{b\ne0,\ I\text{ 为实区间}}
       \frac{\big|e^2\epsilon^2(\varphi_N)_*\mu_{b,N}(I)
                              -\int_I H_b'(u)\,du\big|}{|b|}
                            \longrightarrow0 .                     \tag{3}
$$
区间含无界区间。若需区分 $m_{b,N}$ 在热折点的两个次序，按[谱底端点的夹法](../gauge/escape.md#两个不同的右极限)在 (2) 取真左右极限即可。特别总量有
$$
            e^2\epsilon^2\mu_{b,N}(\mathbb R)
                                 \sim 2\pi^2 |b| .
$$
(3) 是对区间的估计，未给总变差收敛。$H_b$ 的绝对连续性及密度在下节给出。由 (2) 到 (3) 不要求各自单粒子谱壳孤立。

## 变分密度的两端

对 $u>0$，$H_b(u)$ 是下式在[紧支格点约束](mesh.md#结论)下的下确界，
$$
       \frac u2 \sum_l |D_U w|^2+\kappa u^2\sum_x(1-w_x^2)^2
                                +\frac12\sum_p F_p^2 .
$$
它作为 $u^2$ 的函数凹且非降。故正半轴上有左右导数，局部绝对连续。由 (1) 所用[格点能量的细端极限](mesh.md#结论)，
$$
      H_b(u)\sim u E_b,\qquad H'_{b,\pm}(u)\sim E_b
                                     \quad(u\downarrow0) .         \tag{4}
$$
导数的等价由 $u^2$ 变量的左右割线夹出，先取 $(1\pm\eta)u$ 后令 $\eta\downarrow0$。以下各式都对 $b\ne0$ 一致。粗端有
$$
   H_b(u)=2\pi^2 |b|\left(1-\frac4u+O_\kappa(u^{-2})\right),
       \qquad H'_{b,\pm}(u)\sim 8\pi^2 |b|/u^2
                                     \quad(u\to\infty).            \tag{5}
$$
特别在整个正半轴上，
$$
                    H'_{b,\pm}(u)\asymp_\kappa
                                   \frac{|b|}{(1+u)^2}.
$$
中间紧段的界用凹性将关于 $u^2$ 的导数夹在两端已有估计之间。于是零点无额外原子，拼接得 (3)。

证明 (5)。设 $b>0$，在孤立的一张面取 $m=1$，其余为零，$w=1$，取实键角
$\theta=-2\pi d^*m/(u+8)$。用 $1-\cos t\le t^2/2$、
$\|d^*m\|^2=4$、$\|d\|^2\le8$，得能量至多
$2\pi^2(1-4/(u+8))$。互离复制 $b$ 份即上界。

反向用 $0\le w\le1$、主角 $\theta$，令 $D=\sum(m_p^2-m_p)=\|m\|^2-b\ge0$。展开磁能，保留 $2\pi^2\|m\|^2+2\pi\langle d^*m,\theta\rangle$，把每站势能均分给四根相邻键。相应一根键的剩余式为
$$
   \tfrac u2(w_x-w_y)^2+u w_x w_y(1-\cos\theta)
     +\tfrac{\kappa u^2}4\big((1-w_x^2)^2+(1-w_y^2)^2\big)
                                            +2\pi j\theta ,
       \qquad j=(d^*m)_l.
$$
前三项控制 $c_\kappa u\theta^2$，故此式至少 $-C_\kappa j^2/u$。对 $|j|=1$ 可改为
$-2\pi^2(1+C_\kappa/u)/u$。事实上只需在式子非正时估计，这时 $|\theta|\le C/u$，两端 $1-w\le C u^{-3/2}$。用 $1-\cos\theta\ge(1-C/u^2)\theta^2/2$ 再完成平方即可。

紧邻 $m\notin\{0,1\}$ 的键，其 $j^2$ 之和至多 $C D$，由 $m^2\le 2(m^2-m)$ 对这些面成立，邻面为零一时只再付常数。其余 $|j|=1$ 的键至多 $4(b+C D)$，因为值为一的面数至多 $b+\sum_{m<0}|m|$。合并后 $D$ 的损失由 $2\pi^2 D$ 在 $u$ 大时充分吸收。这给第一式，第二式仍用关于 $u^2$ 的两侧割线。
