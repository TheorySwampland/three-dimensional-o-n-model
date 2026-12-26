# 开路径、配对权与化学势阈值

**研究推导，待复核。** 接[可移动点阵的联合压强](budget.md#结论)。取点对总数至多 $\lfloor\lambda L^2\rfloor$，$\lambda>0$。写
$$
       h=h_*(t)=\lim_{b\to\infty}m_b/b,\qquad
       P_0(F)=\sup_{\operatorname{div}v=0}
                        \{\langle F,v\rangle-\int A(t,v)\}.
$$
$h$ 为[连续点词大荷单位谱底](../current/width.md#结论)，由[三向旋转](../current/large.md#恒源压强的旋转)，$G(t,\cdot)$ 恰在闭球 $|H|\le h$ 上取零。允许 $h=0$。以下 $W\in C(D\times D)$、$F\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 为实。

## 环路公式

可取两种有向步。普通步是全空间的一条有向线段 $\ell$，收益为 $\int_\ell F$，代价为 $h|\ell|$。配对步从 $y$ 到 $x$，要求 $x,y\in D$，收益为 $W(x,y)$，代价零。任意有限步闭合路线 $\mathcal C$ 中，记
$$
  B(\mathcal C)=\sum_{\ell}\int_\ell F+\sum_{y\to x} W(x,y),
   \qquad R(\mathcal C)=\sum_\ell|\ell|,\qquad
                n(\mathcal C)=\#\{\text{配对步}\}.
$$
求和分别只读对应种类的步。端点允许重复。则
$$
 \boxed{\quad
   P_\lambda(F,W)=0
     \quad\Longleftrightarrow\quad
      B(\mathcal C)\le hR(\mathcal C)\quad\text{对每条 }\mathcal C .
 \quad}                                                            \tag{1}
$$
若 $P_0(F)=0$，还有
$$
 \boxed{\quad
    \lim_{\lambda\downarrow0}\frac{P_\lambda(F,W)}{\lambda}
       =\max\left(0,\sup_{n(\mathcal C)>0}
                  \frac{B(\mathcal C)-hR(\mathcal C)}{n(\mathcal C)}
             \right).
 \quad}                                                            \tag{2}
$$
右端有限。可在任何**固定** $\lambda$ 用 (1)，仅 (2) 涉及先送格距和体积再减小预算。若固定点对总数且 $W(x,x)=0$，两式仍成立，因为余下预算可在宏观配对测度的对角线上补足。不同微观点的实现由[两位置恢复](budget.md#光滑正负边际的恢复)给出。

## 以路径构造场和势

取一条闭合路线。把普通步视为沿方向的单位线流，求和得向量测度 $T$，变差至多 $R$。把配对步记作 $\Gamma=\sum\delta_{(x,y)}$，则 $\operatorname{div}T=\partial\Gamma$。这个符号来自普通步从正点发出、配对步沿反向闭合。先把全条路线按趋于一的比例向 $D$ 中心收缩，使所有配对端点都留在内部。再按同一个小平移对全条路线作光滑平均，得到光滑紧支场 $T_\delta$ 与正测度 $\Gamma_\delta$。散度关系保持，$\Gamma_\delta$ 质量为 $n$，$\int |T_\delta|\le R$，且
$$
             \int F\cdot T_\delta+\langle W,\Gamma_\delta\rangle
                                          \longrightarrow B .
$$
对任意向量 $u$，
$$
                \lim_{s\downarrow0} A(t,su)/s=h|u|.
$$
由凸共轭取 $|H|\le h$ 得下界。取上界时极大点因 $G$ 在大源处至少二次增长而有界，$s\downarrow0$ 的聚点均在零球。对固定 $T_\delta$ 可用凸性以 $A(t,T_\delta)$ 支配。于是 $s(T_\delta,\Gamma_\delta)$ 在 $sn\le\lambda$ 时可用作[实偏置的下界](budget.md#结论)。这给 (1) 中任一严格违反时的正压强，也给 (2) 的下界，后者取 $s=\lambda/n$。没有配对步时同理，得到 $P_0(F)=0$ 蕴含所有普通闭路无正净收益。

反向取 $c\ge0$，假设每条闭合路线都满足 $B\le hR+cn$。给普通步赋长度 $h|\ell|-\int_\ell F$，给配对步赋长度 $c-W(x,y)$。定义 $\phi(x)$ 为从固定原点到 $x$ 的有向路径长度下确界。所有有限闭路长度非负，任何路径均可用最后一条普通步闭合，故 $\phi$ 处处有限。普通步的两个方向使它全局 Lipschitz，沿坐标和有理方向取差商，并利用配对步，有
$$
             |F+\nabla\phi|\le h\quad\text{几乎处处},\qquad
                W(x,y)+\phi(x)-\phi(y)\le c .
$$
对任意有限费用可行对 $(\gamma,v)$ 积分。若 $h>0$，$A(t,v)\ge h|v|$ 使 $v$ 可积，故可在分部积分前把 $\phi$ 截在大球内再平滑化。截断梯度与原梯度之差一致有界且支撑退出紧集，因 $\phi$ 至多线性增长。若 $h=0$，在 $F$ 的支撑外充分远处 $\phi$ 为常数，先减去这个常数即可。得到
$$
       \langle F,v\rangle+\langle W,\gamma\rangle
                          \le \int A(t,v)+c\lambda .
$$
令 $c=0$ 即得 (1) 的另一半。对 $P_0(F)=0$，每条配对步可改成普通步使路线闭合，净收益变化至多 $\|W\|_\infty+(h+\|F\|_\infty)\operatorname{diam}D$ 每步。因此 (2) 右端有限，取其值为 $c$ 即得上界。

## 两种读法

* $F=0$ 且 $W(x,y)=\psi(x)-\psi(y)$ 时，(2) 右端为
  $$
     \max_{x,y\in D}
           \{\psi(x)-\psi(y)-h|x-y|\}.
  $$
  单一配对和反向线段已达右边。上界将任意路线的每段连续普通折线按首尾缩短，由配对步收益的望远镜关系即得。故正剂量 $s\psi$ 的零压强条件恰为 $s\,\operatorname{Lip}_D\psi\le h$。
* $W=0$ 时，(1) 要求每条普通闭路及每条两端在 $D$ 内的普通折线 $\ell$ 都满足 $|\int_\ell F|\le h|\ell|$。对支在 $D$ 内部的 $F$，这等价于 $\|F\|_\infty\le h$，因为线段可以任意短。真空的[闭环条件](square.md)只检查闭路。有限正面积预算因而能测出同一个大荷谱底，并允许用有端的一形式读数。
