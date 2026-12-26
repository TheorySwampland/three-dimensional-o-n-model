# 径向偶极之间的二点传递因子

**研究推导，待复核。** 沿用[穿层二点](crossing.md)中的记号、合格半径与端点分离 (1)。将相邻层的 $\Lambda_{i+1}/\Lambda_i$ 下界从 $100$ 增大到一个固定充分大的 $M_*$。下文所有常数对这样的层表一致。

存在两个正函数 $D,\widehat D$，只依赖背景表 $I$ 和半径。对 $s(p)\le s(a)$ 有
$$
  \boxed{\begin{aligned}
        K_I(p,a)&\asymp G_{pa}\,D(s(p))/D(s(a)),\\
        K_I(a,p)&\asymp G_{pa}\,\widehat D(s(p))/\widehat D(s(a)).
  \end{aligned}}                                                    \tag{1}
$$
若 $1\le s\le t$，$m=\#\{i\in I:64s\le R_i\le t/64\}$，则
$$
      c\,2^{-m}\le D(s)/D(t)\le C\,2^m                               \tag{2}
$$
及反向函数同样的比较。两点的同向传递经过任意切口都只损失常数。并未把 $D,\widehat D$ 当作互逆。

## 切口处的四腿

将 $I$ 切成相邻的非空两段 $L,R$，$L$ 在内。取
$$
      s(p)\le R_{\min L}/16,\quad
      s(q)=4R_{\max L},\quad s(b)=R_{\min R}/4,\quad
      s(a)\ge16R_{\max R}.
$$
先证
$$
            T_I(p,q;a,b)
                       \lesssim A_b\Lambda_q/\Lambda_b.             \tag{3}
$$
这里 $T_I=F_I/K_I(p,a)$ 如[径向偶极](tower.md)。

对 $R$ 的任一前缀 $J$，含空前缀，先估计另一负端 $y$ 满足
$s(y)\ge \max(4s(q),8R_{\max J})$ 的情形。空前缀去除第二个条件。令 $l=\min(s(a),s(y))$，则
$$
        T_{L\cup J}(p,q;a,y)\le
              C 2^{|J|} A_y\frac{\Lambda_q}{\Lambda_l}.             \tag{4}
$$
空前缀由[三点在外 (4)](tower.md)。增加 $J$ 的末层 $i$，前表记为 $H=L\cup(J\setminus\{i\})$。用[共同分母换向 (8)](tower.md)，误差为
$$
       T_H(p,q;a,u_i)\frac{F_H(p,v_i;a,y)}{F_H(p,v_i;a,u_i)} .
$$
分母至少为 $c K_H(p,a)W_i$。第二个分子中 $v_i,a,y$ 都在 $H$ 外，且 $s(v_i)\le l/4$，由同一三点在外式，分子至多
$C K_H(p,a) A_y\Lambda_i/\Lambda_l$。第一因子用 (4) 归纳得到 $C2^{|J|-1} A_i\Lambda_q/\Lambda_i$。所以误差是所需右端的 $O(\epsilon)$，缩小 $\epsilon_0$ 得 (4)。

再对固定的 $b$ 增加同样的末层。仍设 $n=|J|-1$，第一因子用 (4)。第二个分子用
$$
 \begin{aligned}
    \frac{F_H(p,v_i;a,b)}{K_H(p,a)}
       &\le K_H(v_i,b)+K_H(v_i,a)\frac{K_H(p,b)}{K_H(p,a)}
               \lesssim 2^n A_b .
 \end{aligned}
$$
这里 $K_H(v_i,b)\lesssim 2^n A_i$ 用[去掉两端外偶极 (3)](crossing.md)，$K_H(v_i,a)\asymp A_a$ 用同侧比较，最后的比用[改变大半径端](crossing.md#改变一端)。从 $b$ 到 $a$ 的中间表只增添 $J\setminus\{i\}$ 的至多 $n$ 层。总误差至多
$$
             C\epsilon\,4^n A_b\frac{\Lambda_q}{\Lambda_i}
       \le C\epsilon\,(4/100)^n A_b\frac{\Lambda_q}{\Lambda_b}.
$$
空前缀对 $b$ 的主项用三点在外式。全部相加得 (3)。

## 传递

由[两份流的行列式界 (6)](tower.md)，
$$
  \left|K_I(p,a)K_I(q,b)-K_I(p,b)K_I(q,a)\right|
                    \lesssim K_I(p,a) A_b\Lambda_q/\Lambda_b.
$$
这里 $K_I(q,b)\asymp A_b$ 由[穿层二点 (3)](crossing.md)，且 $\Lambda_q/\Lambda_b\lesssim M_*^{-1}$。所有上界常数在原先 $100$ 分隔下已一致，故可取 $M_*$ 足够大，使右边至多第一个乘积的一半。

设 $\tau(H)$ 是任一非空表 $H$ 的[跨层比较 (4)](crossing.md)中的系数，空表取一。在当前切口，
$$
   K_I(p,a)\asymp\tau(I) A_a,\qquad
   K_I(p,b)\asymp\tau(L) A_b,\qquad
   K_I(q,a)\asymp\tau(R) A_a .
$$
后两式用[去掉两端外偶极 (2)](crossing.md)。若 $p$ 或 $a$ 的 $16$ 倍间隔使中间表少了最内或最外一层，按[增加端层 (7)](tower.md)补回。因此
$$
                       \tau(I)\asymp\tau(L)\tau(R) .                \tag{5}
$$
任何子表都满足此式，常数相同。最后取
$$
                       D(s)=\tau(\{i\in I:R_i\ge64s\}).
$$
用一次 (5)，$D(s)/D(t)$ 可比于 $\tau(\{i\in I:64s\le R_i<64t\})$。该表和 (2) 中的中间表相差至多两层，再用 (5) 及单层比较，证得 (2)。取 $s=s(p),\,t=s(a)$。中间表非空时，按[穿层二点 (2)、(4)](crossing.md)得 (1)。中间表为空时 $G_{pa}$ 保留实际值，用该文 (2) 即可。将所有偶极反向定义 $\widehat D$，证明相同。
