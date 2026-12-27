# 给出全部合并角流后的两组磁腿

**研究推导，待复核。** 有限零场单位球面铁磁图，$N=3,4$，两块 $X,Y$ 各一或二维。用[两组外腿](relative.md#两个标记)的约定。本页在合并的无向边表以外，可以再读出两张实际图上每条键的有向角流之和。两张图在同一处用同样的任意实扭角后，也有一份亏损的绝对值上界。扭转后的关联无需再有固定符号。

## 观察到一套完整定向

设 $P,Q$ 分别为两块上一枚点积，各自按非负端窗求和。可用不同的窗。先不扭转，记
$$
     D=\langle P\rangle\langle Q\rangle-\langle PQ\rangle,
           \qquad W=\langle P\rangle\langle Q\rangle+\langle PQ\rangle.
$$
按所引页的 $\Omega$ 画两枚标记边，四种放置合计后除以二。在 $X$ 块第一份和 $Y$ 块第二份用正号，另两处用负号。$T$ 是两枚标记的号之积。$T=1$ 表示分开，$T=-1$ 表示同图。故 $\Omega(1)=W$，$\int T\,d\Omega=D$。给出 $\mathcal C$，即合并边表及标记端点、各点平方振幅无序对、半边激活和相对定向记录。给定它以后有两套独立同律的定向 $u,v$，副本号 $\sigma_e=u_ev_e$。令
$$
        c=\mathbb E_\Omega[u_{f_X}u_{f_Y}\mid\mathcal C] .
$$
这里条件期望用归一律。于是 $\int c^2\,d\Omega=D$。对任意复读数 $A=A(\mathcal C,u)$ 都有
$$
     \boxed{\qquad
              \left|\int T A\,d\Omega\right|^2
                         \le D\int |A|^2\,d\Omega .
              \qquad}                                               \tag{1}
$$
确实给出 $\mathcal C,u$ 以后 $T$ 的条件均值恰为 $u_{f_X}u_{f_Y} c$。若 $A$ 还可再读第二套定向 $v$ 中任意已由 $\mathcal C$ 确定的关系，式子不变。

在每个二维块，每条键每枚边副本按原余弦展开，$u$ 就是它的实际方向。因而 (1) 控制分开与同图两份未归一测度在上述资料上的差，绝对变差总量至多 $\sqrt{DW}$。特别可只读逐键两份整数流的和、逐点平方振幅无序对及逐键逐块的合并重数。若只读 $\mathcal C$，原有较好的绝对变差界 $D$ 仍在。标量块中的 $u$ 只是一套辅助偶校验号，没有整数流的解释。

## 实扭角的正核

在二维块选每条真键的参考方向，余弦因子改成
$\cos(\phi_i-\phi_j+a_e)$。也可独立给二维块的标记点积加这样的扭角，按端点指定。以下参数只取这批键和标记。用 $\mathcal D(x,y)$ 表两份积分中的下列值。

* 在 $X$ 第一份与 $Y$ 第二份使用参数表 $x$，在 $X$ 第二份与 $Y$ 第一份使用 $y$，没有二维块的位置略去。
* 按分开的两种放法之和减同图的两种放法之和，除以二，再除以**未扭转**的原配分平方。每项只在实际放置的那份图上扭相应标记。

则对任意有限组实参数 $s_j$，
$$
     \boxed{\qquad
        \left[\mathcal D(s_j-s_k,s_j+s_k)\right]_{jk}\succeq0 .
          \qquad}                                                   \tag{2}
$$
事实上将参数表按键复制到所有编号边副本，记 $s\cdot u$ 为有向和。逐边在
$\exp(\mathrm i s_j\cdot u-\mathrm i s_k\cdot v)$ 中代入 $v_e=u_e\sigma_e$，
正号与负号的相位恰为 $s_j-s_k,s_j+s_k$。故矩阵元等于
$$
    \int
      \mathbb E_\Omega[u_{f_X}u_{f_Y}e^{\mathrm i s_j\cdot u}\mid\mathcal C]\,
      \overline{\mathbb E_\Omega[u_{f_X}u_{f_Y}e^{\mathrm i s_k\cdot u}
                                             \mid\mathcal C]}\ d\Omega .
$$
这是 Gram 矩阵。真键和单独保留的标记即使在同一位置也用各自的参数。证明亦允许把同一组额外的非负 $\mathcal C$ 权放到积分中，此时按有向展开理解加权积分。

取 $x,y$ 任意，在 (2) 令 $s_j=(y+x)/2,s_k=(y-x)/2$，得到
$$
 \left|\mathcal D(x,y)\right|^2
       \le\mathcal D(0,y+x)\mathcal D(0,y-x),
                   \qquad 0\le\mathcal D(0,a)\le W .               \tag{3}
$$
上界由相位模长为一即得。以 $Z_a$ 记扭转真键后的配分，$Z$ 为原配分。用 $P_a,Q_a$ 记带标记扭角的观测，用下标 $a$ 表扭后归一律。由 $x=y=a$ 得
$$
    \boxed{\quad
       |\operatorname{Cov}_a(P_a,Q_a)|
         \le (Z/Z_a)^2\sqrt{D\,\mathcal D(0,2a)}
         \le (Z/Z_a)^2\sqrt{DW} .
            \quad}                                                  \tag{4}
$$
若 $J_e$ 是该块真键强，则
$$
    \log(Z/Z_a)
      \le\sum_{e\ {\rm 真键}}J_e(1-\cos a_e)
                  \langle s_i^{\tau_e}\cdot s_j^{\tau_e}\rangle
      \le\tfrac12\sum_{e\ {\rm 真键}}J_e a_e^2 .
$$
首步为原图的 Jensen 及整块反射消掉正弦项。两块各自计数，$\tau_e$ 表相应的块。

## 限制

于是即使只知道原有限图列上 $W$ 有界且 $D\to0$，也可对任意保持 $Z_a/Z$ 有正下界的实扭角列使用 (4)。[磁极点](../arrival/polemode.md)上的同窗两块磁平方即满足这一前提。一般真实曲率的扭角改变了图，不能再把扭后零协方差直接归给原图的 Wick 公式。

(1) 中完整的一套定向仍然读不到两处不同位置的相对副本号。特别，两套定向都给出时 $T$ 本身已经确定，不能将 (1) 用于这种资料。[纯四荷两点读数](sew.md)的格路代价还未由 (4) 消去。
