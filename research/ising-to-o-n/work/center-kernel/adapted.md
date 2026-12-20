# 给定一端后预测中点的两侧后验差

## 一　非负的二阶余项

取紧集 $E\subset\mathbb R^d$ 上的两边缘 $p,q$，用 $e^{\beta x\cdot y}$ 的[配平耦合](action.md)抽 $(X,Y)$。令 $T=\sqrt\beta(X+Y)+G$，$G$ 为独立标准高斯。与[和观测](current.md)不同，以下允许预先给出 $Y$。记 $\varphi$ 为标准高斯概率，$\rho$ 为 $T$ 的律，
$$
 \begin{aligned}
   \ell(z)&=\log(d\rho/d\varphi)(z)=a(z)+c(z),\\
       m(z)&=\nabla a(z)=\sqrt\beta\,\mathbb E[X\mid T=z],\\
       n(z)&=\nabla c(z)=\sqrt\beta\,\mathbb E[Y\mid T=z].
 \end{aligned}
$$
上述分解由 $k(x,z)=\exp(\sqrt\beta\,x\cdot z-\beta|x|^2/2)$ 得到。若实际耦合为 $e^{\beta x\cdot y}\alpha(dx)\gamma(dy)$，就取 $a(z)=\log\int k(x,z)d\alpha(x)$，$c$ 同理用 $\gamma$。因此 $\ell$ 凸，其余项
$$
      B_\ell(u,z)=\ell(u)-\ell(z)-\nabla\ell(z)\cdot(u-z)
$$
是两份给定中点的后验条件律相对熵之和，次序为 $z$ 对 $u$。

取
$$
        T_t=t\sqrt\beta(X+Y)+W_t,\qquad
        \mathcal F_t=\sigma(Y,(T_s)_{s\le t}),\quad 0\le t\le1,
$$
$W$ 为独立布朗运动，$T=T_1$。令 $v$ 是该滤过下有界可预测过程，$V=\int_0^1v_tdt$，$H=T+V$。记 $L=L_q(Y,T)$ 为[中点熵的单侧部分](../center-plane/geodesic.md#平分熵)，使用此处的 $k$ 和核。则
$$
 \boxed{\quad
   \mathbb E[(n(T)-m(T))\cdot V]
       +\mathbb E B_\ell(H,T)
       +D(\operatorname{Law}(H)\Vert\rho)
                 \le 2L+\int_0^1\mathbb E|v_t|^2dt .
 \quad}                                                             \tag{1}
$$

证明时写 $\alpha_q$ 为 $q$ 的自耦合配平测度。对 $Y,H$ 有
$$
 \begin{aligned}
 L_q(Y,H)=\ &D(\operatorname{Law}(Y,H)\Vert q\otimes\varphi)
                    -\tfrac12 D(\operatorname{Law}(H)\Vert\varphi)\\
         &-\mathbb E[\log k(Y,H)+\log(d\alpha_q/dq)(Y)]\ge0 .
 \end{aligned}
$$
给定 $Y$ 后，$T_t$ 的预测漂移为
$$
             b_t=\sqrt\beta\,Y+\mathbb E[m(T)\mid\mathcal F_t].
$$
这里给定 $T$ 后 $X,Y$ 独立，轨道桥也独立于两端，所以由塔式法则得到这个表达式。由[平均漂移的条件熵界](../center-plane/geodesic.md#条件熵还原成无条件熵)，第一项至多为 $\tfrac12\int_0^1\mathbb E|b_t+v_t|^2dt$，在原轨道 $v=0$ 时取等。第二项中有精确分解
$$
        D(\operatorname{Law}(H)\Vert\varphi)-D(\rho\Vert\varphi)
       =\mathbb E[\ell(H)-\ell(T)]+D(\operatorname{Law}(H)\Vert\rho).
$$
代入并用 $\mathbb E\int b_t\cdot v_tdt=\mathbb E[(\sqrt\beta\,Y+m(T))\cdot V]$，即得 (1)。这一估计允许 $V$ 依赖整个已知端点。证明保留了边缘熵改变量的下界，与[原实层上的单侧变换](neighbor.md#二保留两项相对熵)是同一个变分步骤。

## 二　两侧后验在一端的信息下的预测

取 $v_t=\tfrac12\mathbb E[n(T)-m(T)\mid\mathcal F_t]$ 并去掉 (1) 中两个非负项，得
$$
 \boxed{\quad
  \int_0^1\mathbb E\left|
       \mathbb E[m(T)-n(T)\mid Y,T_t]\right|^2dt
                              \le8L\le 8 S(p,q) .
 \quad}                                                             \tag{2}
$$
条件期望可用布朗桥写成连续的版本，因为给定 $T_t,Y$ 后过去轨道不再提供关于终点的信息。被积函数随 $t$ 非减，故在任意 $t<1$ 处至多为 $8L/(1-t)$。尤其在 $t=0$，
$$
     \beta\mathbb E\left|
         \mathbb E[X\mid Y]-\mathbb E[\mathbb E[Y\mid T]\mid Y]
                          \right|^2 \le8L .                          \tag{3}
$$
也可以交换 $X,Y$。该式的第二项是已经观测过中点后对原已知端点的预测，再按原端点条件平均，未用自耦合去替换真实边。

## 三　两条同步轨道中的必要条件

取[三层比较](../center-plane/geodesic.md#给定共同中层的同步观测)的 $X,Y,Z$，分别用 $X,Y$ 和 $Z,Y$ 形成上述两份后验函数 $m_\pm,n_\pm$。按该文使用同一个已知 $Y$ 和同一个布朗创新生成两条轨道，记终点为 $T,U$。写
$$
 \begin{aligned}
       d_t&=\mathbb E[m_-(T)-m_+(U)\mid\mathcal F_t],\\
       e_t&=\mathbb E[n_-(T)-n_+(U)\mid\mathcal F_t],\\
       s&=S(p,q)+S(q,r),\qquad
       \mathcal A=\int_0^1\mathbb E|d_t|^2dt .
 \end{aligned}
$$
两条轨道与 $Y$ 分别都能恢复同一布朗创新，故两个滤过相同，(2) 给出
$$
 \boxed{\begin{aligned}
       &\int_0^1\mathbb E|d_t-e_t|^2dt\le16s,\\
       &\left|\mathbb E[(T-U)\cdot(n_-(T)-n_+(U))]-\mathcal A\right|
                                            \le 4\sqrt{\mathcal A s}.
 \end{aligned}}                                                      \tag{4}
$$
第二行只用 $T-U=\int_0^1d_tdt$ 和 Cauchy。由 (1) 取 $\pm v$ 相加，两条轨道还给出
$$
 \mathbb E B_{\ell_-}(T+V,T)
      +\mathbb E B_{\ell_-}(T-V,T)
       \le 4S(p,q)+2\int_0^1\mathbb E|v_t|^2dt                       \tag{5}
$$
及右端的对应式。

若中心异常，在[共同层距](window.md#二所有长度共用同一批层距)上 $s=o(R_j-V_0)$，但[省层估计](../center-plane/geodesic.md#省去中间一层)要求 $\mathcal A\ge c(R_j-V_0)$。所以 (4) 中两个过程在相对二阶均值下必须相同到 $o(1)$，且两者都不能小。尽管生成时 $Y$ 已经共用，$n_-(T)$、$n_+(U)$ 是两个不同中点各自单独对 $Y$ 的后验均值，不能在 (4) 中将二者之差设为零。
