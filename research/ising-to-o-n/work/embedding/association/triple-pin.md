# 三点同向固定的磁化与双流命中

取[相接微分边](incident.md)的有限零场铁磁 Ising 图，$r\ne s,\ e=ry$，允许 $s=y$。若 $G'_{rs}>0$，把 $\lambda_{rs}$ 除以该质量得概率。并图中 $r$ 的分量与含 $s,y$ 的分量不同。记一点 $a$ 落入这两个分量的概率依次为 $A,B$，令
$$
                 m=\mathbb E[\sigma_a\mid
                         \sigma_r=\sigma_s=\sigma_y=+1].
$$
则
$$
             \boxed{\quad \sqrt A+\sqrt B\ge m,
                           \qquad A+B\ge m^2/2. \quad}                \tag{1}
$$
它同时控制 $G_{ra},G_{sa},G_{ya}$ 三个读数，包括和微分边不相接的标号 $s$。若 $s=y$，三角形给出的[系数例](incident.md#系数)表明 $1/2$ 仍是最优统一常数。

## 证明

置
$$
 u=G_{ra},\quad v=G_{sa},\quad w=G_{ya},\qquad
 g=G_{rs},\quad h=G_{ry},\quad l=G_{sy},\quad D=l-gh=G'_{rs}.
$$
在上述概率下令 $T=C_s$，$U=G^{V\setminus T}_{ra}$，已删点的相关读作零。由[相接微分边式 (2)](incident.md#两个平方和一项余量)，
$$
    A=\mathbb E U^2,\qquad
    B=\mathbb E(u-U)^2+\frac{(v-gu)(w-hu)}{D}.                        \tag{2}
$$
这里 $G'_{ra}=w-hu$。另令 $F=\mathbb E_{\rm Ising}[\sigma_r\sigma_s\sigma_y\sigma_a]$。按源 $s,y$ 和空的双流先固定 $T$，有
$$
        2D\,\mathbb E U=ul-gw-vh+F.                                 \tag{3}
$$
确实在这份以真空配分平方为分母的双流中，余图相关 $G^{V\setminus T}_{ra}$ 的积分，是源 $sy,ra$ 的两份流中 $s$ 与 $r$ 不通的质量。故它等于 $ul$ 减去四个标号全部连通的质量。切换后，源 $r,s,y,a$ 和空的总质量 $F$ 中，三种配对读数之和 $ul+gw+vh$ 把全连通部分计三次，恰分两对的部分计一次。相减即得 (3)。当标号重合时按带编号的端点配对计数，仍成立。

取
$$
 d=\frac{D}{(1+g)(1+h)},\qquad
 b=\frac{v-gu}{1+g},\qquad c=\frac{w-hu}{1+h},\qquad
 z=m-u,\qquad t=u-\mathbb E U .
$$
钉正 $r,s$ 给 $a$ 的磁化 $u+b$，钉正 $r,y$ 给 $u+c$。由 Griffiths 的增场比较，$0\le b,c\le z$，且由删点比较 $t\ge0$。三点共同钉正的磁化为
$$
                    m=\frac{u+v+w+F}{1+g+h+l}.
$$
代入 (3) 得
$$
                    b+c=(1+d)z+2dt.
$$
于是有精确分解
$$
          \frac{bc}{d}=z^2+2zt+\frac{(z-b)(z-c)}d.
$$
把它代入 (2)，得到
$$
 \boxed{\quad
     A=(\mathbb E U)^2+\operatorname{Var}(U),\qquad
     B=(m-\mathbb E U)^2+\operatorname{Var}(U)
                       +\frac{(z-b)(z-c)}d .
 \quad}                                                             \tag{4}
$$
所有余项非负，故得 (1)。

## 对四点响应的作用

沿用[四点路径余量式 (5)](ursell-path.md#两个带标号的分量)，若微分边与 $o$ 相接，将 (1) 用于标号对 $o,j$ 及 $o,k$，取命中点 $g$，可将[相接边应用](incident.md#四点应用)中各自的 $G_{og}^2$ 换成钉正该对与微分边全部端点后的磁化平方。若微分边改为与 $j$ 相接，在标号对 $o,j$ 的命中项中仍能得到 $G_{og}^2$，因为三点同向固定已包含 $o$。微分边与所取的标号对没有公共端点时，需另行处理四个不同端点的情形。
