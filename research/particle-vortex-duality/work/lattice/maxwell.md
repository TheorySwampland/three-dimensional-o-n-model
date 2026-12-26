# 一份软标量 Maxwell 格点模型的精确自旋表示

研究推导，待复核。这里在 Goldstein–Guevara（GG）的**原格权重**上作变换，不取 London 极限。除了真空，另定义一族有外单极的配分；后者未包含在 GG 的主定理中。所得自旋权含涡线代价，与[余弦 XY](cosine.md)不同。

## 有限环面和方向

在三维周期立方格取正定向 $(0,1,2)$。格距先取一。格边角为 $b$，整数二上链为 $m$，使单位电荷的面磁通为 $F=db+2\pi m$。Hodge 星号把原格正向面送到穿过其中心的对偶边，按 $(12,-02,01)$ 取分量。记
$$
    R=*d,\qquad n=*m,\qquad X=*F/(2\pi)=n+Rb/(2\pi).
$$
在对偶格设 $(D\theta)_{xy}=\theta_y-\theta_x$，$\partial=-D^\mathsf T$ 是净流出。于是 $\partial R=0$，$\partial n$ 就是每个立方体的 $dm$。原格格点、对偶格格点和面心间的半格平移随星号一起使用。以下范数和内积均对所有正向元胞数一次，复源处对二次式作双线性延拓。

原格半径 $r_x\ge0$，$b_l\in(-\pi,\pi]$。以 $g=e_f>0$、$c=g^2/(4\pi^2)$，$\lambda_f>0$ 记
$$
\begin{aligned}
   d\nu(r)&=\prod_x r_x\exp[-\lambda_f(r_x^2-r_f^2)^2-\delta m\,r_x^2/2]dr_x,\\
   H(r,b)&=\prod_{l=xy}\exp[-(r_x^2+r_y^2)/2+r_xr_y\cos b_l],\\
   Z_q(h)&=\sum_{\partial n=q}\int d\nu(r)\int db\ H(r,b)
       \exp[-\|X\|^2/(2c)+i\langle h,X\rangle].
\end{aligned}                                                    \tag{1}
$$
$h$ 是对偶边源，$db$ 的积分符号表示每条边的 Haar 概率乘积，与上文外微分由位置区分。$q$ 是对偶点上的整数零和表。总荷非零时配分为零。这里包含全部周期绕数。$q=0$ 时令 $b=g B$，(1) 与 GG 的 [boxIntegral](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/BoxIntegral.lean)、[weight](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Weight.lean)、[curv](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Curv.lean) 只差与源无关的常数。$q\ne0$ 表示在给定立方体把约束改成 $dm=q$，不再另乘局部权。

## 定理一　有涡线代价的 Villain 权

设 $I_j(t)$ 是 $e^{t\cos v}$ 的第 $j$ 个 Fourier 系数。令 $k$ 遍历对偶整数一上链，定义
$$
 W(k)=\int d\nu(r)\prod_{l=xy}
 e^{-(r_x^2+r_y^2)/2} I_{|(R^\mathsf T k)_l|}(r_xr_y).
$$
每项正，$W(-k)=W(k)=W(k+D z)$ 对任意整数点函数 $z$ 成立；$W(k)\le W(0)<\infty$。有常数 $C$ 与 $q,h$ 无关，使
$$
 \boxed{\quad Z_q(h)=C\int d\theta\ e^{i\langle q,\theta\rangle}
       \sum_{k}W(k)
        \exp[-c\|D\theta+h-2\pi k\|^2/2].\quad}                     \tag{2}
$$
$\theta$ 用对偶格点上的圆周 Haar 概率。特别地，$Z_q(0)/Z_0(0)$ 是这份自旋模型的角角色矩。若 $Y=c(D\theta-2\pi k)$，则真空有
$$
    E[X_e X_f]=c\,\mathbf1_{e=f}-E[Y_eY_f].
                                                                    \tag{3}
$$
左边按 (1)，右边按 (2)。$c$ 是此处单位磁通和角变量下的接触系数。带单极及高阶版本分别对 (2) 保留角角色和继续微分即可。

**推导。** 用 $\int e^{i\langle\theta,q-\partial n\rangle}d\theta$ 插入约束，因 $\partial R=0$，可把 $\langle D\theta,n\rangle$ 换成 $\langle D\theta,X\rangle$。逐边用
$$
 \sum_{j\in\mathbb Z}e^{-(j+t)^2/(2c)+iv(j+t)}
 =\sqrt{2\pi c}\sum_{k\in\mathbb Z}
       e^{-c(v-2\pi k)^2/2} e^{2\pi i kt},
$$
其证明是对左边按周期变量 $t$ 取 Fourier 系数。$t=(Rb)_e/(2\pi)$，故剩下的边角积分读出 $W(k)$。因 $0<H\le1$ 且 $\nu$ 有限，两边级数在有界复源上一致绝对可积。式 (3) 是二次求导。

(2) 中 $R^\mathsf T k$ 是整数涡线。即使取均匀半径 $r_x=r>0$，$I_j(r^2)/I_0(r^2)$ 在 $j\ne0$ 时仍严格小于一，故只把半径固定并不能去掉这项代价。与 [Neuhaus、Rajantie、Rummukainen，式 (15)、(32)](https://arxiv.org/pdf/cond-mat/0205523v2#page=5) 的冻结模型相比，(2) 保留了软标量和全部拓扑扇区。

## 定理二　分出 Coulomb 自能

设 $L=D^\mathsf T D$，$G=L^+$ 在常数上取零。$P=1-DG D^\mathsf T$ 是到 $\ker\partial$ 的正交投影，**保留**所有调和一上链。写
$$
     E_q=\langle q,Gq\rangle,\qquad v_q=DGq,\qquad
     \mathcal K=\mathbb Z^{\mathrm{edge}}/D\mathbb Z^{\mathrm{site}} .
$$
有
$$
\frac{Z_q(h)}{Z_0(0)}
 = e^{-E_q/(2c)-i\langle v_q,h\rangle}
   \frac{\displaystyle\sum_{[k]\in\mathcal K} W(k)
       e^{-c\|P(h-2\pi k)\|^2/2}
       e^{2\pi i\langle v_q,k\rangle}}
        {\displaystyle\sum_{[k]\in\mathcal K} W(k)e^{-c\|2\pi Pk\|^2/2}} .
                                                                    \tag{4}
$$
分子各项与代表元无关，因为 $D^\mathsf T v_q=q$。特别地 $Z_q(h+D\xi)=e^{-i\langle q,\xi\rangle} Z_q(h)$。

**推导。** 在 (2) 固定一个根点角为零。按 $[k]$ 分组，其余点上的整数平移把角积分恰好铺开为实积分。完成平方，平移量是 $G D^\mathsf T(h-2\pi k)$ 减去其根点值。零和 $q$ 在固定根高斯下的方差为 $E_q/c$，可从固定根空间到均值零空间作线性变量替换看出。先取实源，再作整函数延拓。绝对收敛也可直接由 $P$ 是有理矩阵且 $Pk=0$ 的整数链皆为整数梯度得到。

对任意实边表 $s,t$，
$$
\begin{aligned}
 &e^{-c\|Ps\|^2/2}\le Z_0(s)/Z_0(0)\le1,\\
 &\left|Z_q(s+it)/Z_0(0)\right|
 \le \exp\{-E_q/(2c)+\langle v_q,t\rangle+c\|Pt\|^2/2\}\,Z_0(s)/Z_0(0).
\end{aligned}                                                       \tag{5}
$$
第一行下界取 $k$ 与 $-k$ 的平均，用 $\cosh\ge1$；上界来自 (1)。第二行在 (4) 直接取模。真空下这也证明 $E\exp\langle t,X\rangle\le\exp(c\|Pt\|^2/2)$，参照 GG 的 [GaussianDomination](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/Interface_GaussDom_v3_p435b_ag.lean#L1009)。

特别地，$\|v_q\|^2=E_q$，故对每个固定阶 $p$，
$$
 \left|\frac{\partial_{h_1}\cdots\partial_{h_p} Z_q(s)}{Z_0(0)}\right|
  \le C_p e^{-E_q/(4c)} \prod_{j=1}^p \sqrt c\,\|h_j\|_2 .           \tag{6}
$$
这里导数沿实表 $h_j$ 取。只需舍去零表，对复参数半径 $1/(\sqrt c\|h_j\|_2)$ 用 Cauchy 公式，在 (5) 中吸收 $\langle v_q,t\rangle\le E_q/(4c)+c\|t\|^2$。无须先假设带单极的热力学极限。

## 格距和可比结论

取 GG 的 $\epsilon=\delta_0 5^{-N}$、$e=e^{-\ell}/\sqrt{\delta_0}$，$g^2=e^2\epsilon$。由 [Phi](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Phi.lean)，对光滑紧支 $H$，单位磁通读数为
$$
      \Phi((e/2\pi)*H)=\langle h,X\rangle,
          \qquad h_l=\epsilon H_{i(l)}(\epsilon x_l),
$$
$x_l$ 是对偶边中点，正好也是原格面心。于是 $c\|h\|^2\to e^2\|H\|_{L^2}^2/(4\pi^2)$。在各格距先取热力学极限，再取任意已有真空连续聚点，(5) 给
$$
   e^{-e^2\|H\|_{L^2}^2/(8\pi^2)}\le Z((e/2\pi)*H)\le1.
$$
(3) 同时给对偶自旋模型的线性响应，接触项已经固定。对非零整数 $q$，$L\le12 I$ 给 $E_q\ge\|q\|^2/12$。由 (5)–(6)，**任何只作多项式定标的裸单极**，在固定 $e$ 下连同有限多个光滑磁通插入，分离读数皆指数趋零。对固定数目的磁窗求和只付格距的固定负幂。格点重合使总 $q=0$ 的项须另算。这一结论在选定的反项和环面族之前就成立。[短距障碍](defect.md)还处理任意乘法定标下完整二点分布的可能性。

(2) 的实际自旋刚度参数 $c=e^2\epsilon/(4\pi^2)$ 趋零，同时涡线权 $W$ 随格距变。既未给出这些模型的临界温度，也未把它们沿同一列化成普通余弦 XY 的温度形变。上文的推导不要求 GG 的四点结论，不改变其选族量词。
