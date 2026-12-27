# 二维可达层的全段长度上界

**实变量定理，研究推导待复核。** 设 $E$ 有限维，$A$ 为固定的二维子空间，$B$ 为完全对称的三线性型。只要求
$$
     \boxed{\qquad u\in A,\ B(u,A,A)=0\quad\Longrightarrow\quad u=0 .\qquad}
$$
也就是 $B$ 在 $A$ 上的二元三次式不为一次式的立方。对[环境方程 (1)](subspace.md#慢簇只须与可达层交于一条线)，当 $\sup R+\epsilon$ 充分小时，有
$$
     \boxed{\qquad
        \int_0^T |v|\,dt\le C_*\big(R(0)+R(T)\big).
            \qquad}                                                  \tag{1}
$$
常数及门槛可依赖 $E,A,B$ 和方程的上盖常数。允许矩阵在非可达部分的大小远超过在 $A$ 上的大小，允许 $B$ 在 $A$ 外的任意简并。不假定矩阵分块对角。

若进一步对任一非零 $u\in A$ 有 $B(u)u\ne0$（值取在 $E$），则
$$
          \int_0^T |v|\,dt\le C_*
             \left(\sqrt{|v(0)|}+\sqrt{|v(T)|}+H^{-1}
                         +\min(\|S(0)\|,\|S(T)\|)\right).             \tag{2}
$$

## 只重建可达位移

按 $\dim E$ 归纳证明 (1)。二维是[整层的二维定理](../mobility/double.md)，下面的证明也适用，归纳只在可达层包含在真子空间时使用。取 $J:\operatorname{Sym}(E)\to A$ 为先限制到 $A$ 再用 $B_A$ 的一份左逆。置
$$
 \begin{aligned}
       x&=-JS,\quad Z=S+B(x),\qquad
       b=v+Zx-\tfrac12 B(x)x,\\
       P&=\langle b,x\rangle-\tfrac12\langle Zx,x\rangle
                                  +\tfrac16B(x,x,x).
 \end{aligned}
$$
有 $|P|\le C R^3$，$|R'|\le C\gamma$，其中 $\gamma=w+p^{-2}$。沿 $\sup R+\epsilon\to0$ 有
$$
    |x'-v|+\|Z'\|\le C\delta\gamma,\quad
    |b'|\le C\delta R\gamma,\quad
            |P'-w^2|\le C\delta R^2\gamma,\qquad \delta\to0.         \tag{3}
$$
用 $JB(v)-v=O(\operatorname{dist}(v,A))$，其余如[三次函数的导数 (3)](../mobility/length.md#随速度和矩阵一起构造三次函数)，可取 $\delta=\epsilon+\sup R$。这里 $p^{-8}\le R^6\gamma$。矩阵常量 $Z$ 仍在整个 $E$ 上取值。

## 定比区间的上界

固定 $0<c<C'$。若一段 $I$ 上 $ch\le R\le C'h$，有
$$
                   \ell(I)\le C_{c,C'}(h+\omega(I)).                 \tag{4}
$$
用 $d\ell=\gamma\,dt$，$d\omega=p^{-2}dt$。取 $M>1+2C'/\mu$，$\mu$ 如[一次折返 (1)](turn.md)。则对区间内每份长度 $Mh$ 的子段 $J_0$，有固定 $c_0>0$ 使
$$
                \int_{J_0} w^2\,dt + h^2\omega(J_0)\ge c_0 h^3.
$$
否则即有一列满足[定比弧段 (2)](subspace.md#定比弧段)的区间，取 $l=M$，由低维归纳及一次折返矛盾。把 $I$ 依次按此长度分段，(3) 的误差每次至多 $C_{c,C',M}\delta h^3$，吸收后相加，只付三次函数的端差 $O(h^3)$ 和 $h^2\omega(I)$，不满段补 $Mh$ 即得 (4)。

## 峰内辨认整张常量矩阵

存在固定 $\lambda\in(0,1/4)$ 和 $\kappa>0$。若 $h$ 是一子段 $I$ 上的最大 $R$，两端 $R\le\lambda h$，则 $\omega(I)\ge\kappa h$。在围住该最大点的从 $\lambda h$ 到 $\lambda h$ 的子段中也成立。

否则可取两端量都是 $o(h)$、$\omega(I)=o(h)$ 的反例列，同时 $\sup R+\epsilon\to0$。固定 $0<\alpha<1/2$，从最大点向两端各走到第一次 $R=\alpha h$，记中间为 $I_\alpha$。由 (4)，$\ell(I_\alpha)\le C_\alpha h$。在这一段 (3) 给
$$
 \begin{aligned}
   \int_{I_{1/2}}w^2\,dt &\le C\alpha^3 h^3+C_\alpha\delta h^3,\\
      \sup_{I_{1/2}}\|Z\|&\le C\alpha h+C_\alpha\delta h .
 \end{aligned}
$$
先取列上极限再送 $\alpha\downarrow0$，两行分别为 $o(h^3),o(h)$。由 $|R'|\le C\gamma$ 及 (4)，有 $\ell(I_{1/2})\asymp h$。故 (2) 型定比弧段的假定成立，这里指[缩放前的条件](subspace.md#定比弧段)。因第二行同时给 $Z/h\to0$，该极限弧上 $D_*=-B(\lim x/h)$，属于 $B(A)$。由[去掉常量矩阵后的情形](turn.md#去掉常量矩阵后的情形)，$R/h$ 严格单调。这与两端同为 $1/2$ 而内有最大值一矛盾。

于是 (4) 和峰内的 $\omega$ 下界正给出[二进分档求和](../mobility/double.md#同一份端点余量只计有限次)所用的两项估计。该处对任意连续正函数 $R$ 按分支计费，跨过许多上档的分支按 $h/R$ 摊分，只付一次 $O(\omega([0,T]))$。再用 $\omega([0,T])\le2/H$ 得 (1)。这封闭了环境维数的归纳。

## 只留一个矩阵端点

若 (2) 失败，取 $\epsilon+\sup R\to0$ 时右边括号为 $o(L)$ 的反例列，$L=\int w$。由 (1)，$L\to0$。若小矩阵在右端，则用 $v(T-t),-S(T-t)$ 反向，原张量不变。$|R'|\le C\gamma$ 给 $\sup R=O(L)$。记 $y=\int_0^t v$，则一致有
$$
      \operatorname{dist}(y,A)=o(L),\quad
      S=-B(y)+o(L),\qquad v=\tfrac12 B(y)y+o(L^2).
$$
最后一式用 $\int (w^2+p^{-8})=O(L^3+H^{-7})$ 及 $v(0)=o(L^2)$。右端 $|v(T)|=o(L^2)$。按附加条件考察 $y(T)/L$ 的任一极限即得 $y(T)=o(L)$，从而 $S(T)=o(L)$，与 (1) 矛盾。
