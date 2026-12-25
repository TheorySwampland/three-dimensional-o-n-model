# 未知双端常数时的中性远腿响应

**研究推导，待复核。** 在[最高荷的远端恒等式](../kelvin/top.md)的三维自由 XY 非高斯伸缩协变子列上，记 $q=2\Delta\in(0,3)$，$G(x,y)=|x-y|^{-q}$，$c=1-1/d=a/2$，$b=b_2$。以下**不要求** $b=a$、共形性或二点平方收敛。

## 远腿的下界

取三个互异位置 $x,u,v$。记
$$
  S_\infty(x,u;v)=\lim_{|y|\to\infty}
       |y|^q\langle Z(x)Z(u)\bar Z(v)\bar Z(y)\rangle .
$$
该极限和 $x,u$ 近点的统一性见[一侧远腿](../endpoint/leg.md)。写 $E(x,y)=\Re[Z(x)\bar Z(y)]-G(x,y)$。则
$$
 \boxed{
 \begin{aligned}
    \tfrac c2(G_{xu}+G_{xv}) &\le
       \lim_{|y|\to\infty}|y|^q\langle E(x,y)E(u,v)\rangle\\
      &=\tfrac12\big(S_\infty(x,u;v)+S_\infty(x,v;u)\big)-G_{uv}\\
      &\le \tfrac12 S_\infty(u,v;x).
 \end{aligned}}                                                       \tag{1}
$$
于是再取 $u,v\to z\ne x$，三者均趋于 $cG_{xz}$。特别地，异色比较在此顺序下的绝对亏损趋零。固定有限间隔先让两个中性对同时收缩时，[同号双端](collision.md)只给中性协方差上界 $(b/2)G_{xz}^2$。两条外腿的尺度极不相同时，(1) 读出的常数为 $c$，还不能据此直接把双端的 $b/2$ 替换成它。

## 一个对数平均的负端

对固定有限正标签表，$f$ 表示这些点的非负线性组合，$F$ 为总权。取
$$
              Y=\frac1m\sum_{j=1}^m R_j^q\,\delta_{R_j e_1} .
$$
先送 $R_1$ 及相邻倍率均趋于无穷，再令 $m\to\infty$，或用相应对角列。用 $\bar Z(Y)$ 记负端，按[多处点裂](joint.md)理解。则
$$
          H(f,Y)=\langle\exp(Z(f)+\bar Z(Y))\rangle
                         \longrightarrow(1+F/d)^d.                  \tag{2}
$$
为免误读，$Y$ 不断退向无穷远，(2) 不是一枚固定点上的双端点裂常数。

先取正端为一枚点，则负端皆在同一侧，点裂次数至多 $d$。二点趋一。负端两腿落在不同半径时，归一四点趋于 $a$，同半径的总权只有 $1/m$，可用异号配对界。于是根参数平方和趋于 $1-a/2=1/d$，所有参数均趋 $1/d$。正端一般时，对任一不同半径的两枚负腿，正腿间距与最近的负半径之比也趋零，由[靠拢与远移的联合极限](../endpoint/leg.md#结论)得同样的四点值 $a$。同半径仍用配对界。故
$$
        D(f;Y,Y):=G(f,Y)^2-\tfrac12\langle Z(f)^2\bar Z(Y)^2\rangle
                               \to F^2/d .
$$
取 $x$ 为其中某个正点，由相同计算和极化，$D(f-F\delta_x;Y,Y)\to0$。由[有号方向的根表收缩 (6)](collision.md)，两份根表距离趋零。总质量也相同，故得 (2)，没有遗失指数项。

## 额外一枚负腿

在 (2) 中再加入负腿 $t\delta_v$，$v$ 与全部正端互异。记 $G_f=G(f,v)$，
$$
          D_f=F G_f-\tfrac12 S_\infty(f,f;v).
$$
则
$$
  \lim\partial_t H(f,Y+t\delta_v)\big|_{t=0}
       =(1+F/d)^{d-1}\left((1+F/d)G_f-D_f\right).                  \tag{3}
$$
事实上按[三变量行列式逼近](linear.md#一团的一次截断)，对固定 $f$ 用正半定矩阵 $A,B$ 代表两枚负窗 $Y,\delta_v$。$A$ 的前 $d$ 个特征值趋 $F/d$，余迹趋零，由 (2) 得到。$\operatorname{tr}B\to G_f$ 且 $\operatorname{tr}(AB)\to D_f$，这是对数二次项的混合系数。因 $A$ 的特征值统一趋近 $\{0,F/d\}$，有
$$
        (I+A)^{-1}=I-A/(1+F/d)+o_{\rm op}(1) .
$$
乘 $B$ 取迹再乘行列式即给 (3)。如有多个位置的指派或点裂极限，先固定其几何，选择充分精细的行列式逼近，再依次取极限。有限正端的振幅各阶系数由紧一致整函数界或有限极化取得，因到 $Y$ 的加权二点总费用有统一界。

令 $f=X\delta_x+U\delta_u$。对 (3) 比较 $X^d U$，并按标签阶乘换回磁矩，得到
$$
   \lim\frac{\langle A_d(x) Z(u)\bar Z(Y)^d\bar Z(v)\rangle}
                        {(d!)^2/d^d}
                =d S_\infty(x,u;v)-(d-1)(G_{xv}+G_{uv}) .           \tag{4}
$$
这里使用 $S_\infty(x,x;v)=aG_{xv}=2cG_{xv}$。同时 $\langle A_d(x)\bar Z(Y)^d\rangle\to(d!)^2/d^d$。对最高荷和中性偶极 $u-v$ 使用[余弦 Ginibre](../../os/cluster.md#分量不等式)，先在每个原格点表施行，再作点裂、远端平均及极限。将 (4) 中的 $u,v$ 互换取平均，减去 $G_{uv}$，即得 (1) 左界。右界直接用[异色比较 (6)](neutral.md#正交分量的亏损)。最后的共同极限来自 $S_\infty(u,v;x)\to aG_{xz}$。
