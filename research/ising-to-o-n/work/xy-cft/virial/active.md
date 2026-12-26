# 负端与径向偶极重合时的真实荷比

**研究推导，待复核。** 取[穿层四腿](span.md)的 $I,\epsilon$ 和常数 $c_0$。除保持它的条件外，固定 $c_1>0$，假定
$$
                  r(v_i,u_i)\ge c_1 R_i\qquad(i\in I).
$$
$\epsilon$ 的小常数条件只依赖 $c_0$ 与模型，**不依赖 $c_1$**。可在选定 $\epsilon$ 后再取小的 $c_1$。以下隐常数可以依赖两者。

外标签仍按该文要求。负标签 $a$ 现在还可以选表中偶极的任一端。对外标签、$u_i$、$v_i$ 依次定义
$$
                    \alpha_I(a)=1,\quad\Theta_i,\quad W_i .
$$
对任意合格半径的点 $x,y$ 定义
$$
     H_I(x,y)=
       \begin{cases}
          A_y D(s(x))/D(s(y)),&s(x)\le s(y),\\
          A_x \widehat D(s(y))/\widehat D(s(x)),&s(x)>s(y),
       \end{cases}
$$
$D,\widehat D$ 取自[传递因子 (1)](factor.md)。若 $x,y$ 是分离的异号外标签，则 $H_I(x,y)\asymp K_I(x,y)$。将同层 $u_i,v_i$ 互换，只改变 $H_I$ 一个固定倍数。从表中去掉任一层，同样只改变 $H_I$ 固定倍数，因为在每个 $\tau$ 中至多用两个[切口 (5)](factor.md#传递)即可删去这一层。

对正外标签 $p,q$ 及放宽后的负标签 $a,b$，置 $P=\{p,q\}, N=\{a,b\}$，$\sigma(P), B_I(E)$ 如[穿层四腿](span.md)，则
$$
 \boxed{\begin{aligned}
      K_I(p,a)&\lesssim H_I(p,a)/\alpha_I(a),\\
      F_I(P;N)&\lesssim
        \sigma(P) B_I(E)\,
             \frac{H_I(p,a)H_I(q,b)+H_I(p,b)H_I(q,a)}
                           {\alpha_I(a)\alpha_I(b)} .
 \end{aligned}}                                                     \tag{1}
$$

## 一次近的异号配对

固定 $i\in I$，记 $J=I\setminus\{i\},u=u_i,v=v_i$。先证
$$
       F_J(p,v;u,u)\lesssim K_J(p,u)W_i/\Theta_i.                   \tag{2}
$$
这里 $u,v$ 虽已不是背景标签，它们之间的分离常数只有 $c_1$，不能径直代入[穿层四腿](span.md)，否则其所需的 $\epsilon$ 可能随 $c_1$ 缩小。

用[共同分母 (8)](tower.md)逐层去掉 $J$。记 $J'$ 为尚未去掉的各层，$\ell\in J'$ 为本次去掉的一层，$L=J'\setminus\{\ell\}$，则
$$
  T_{J'}(p,v;u,u)
    \le T_L(p,v;u,u)
       +T_L(p,v;u,u_\ell)\,
            \frac{F_L(p,v_\ell;u,u)}{F_L(p,v_\ell;u,u_\ell)} .
$$
分母至少为 $cK_L(p,u)W_\ell$，由[穿层四腿 (3)](span.md#经过一层的两点比)和[端层比较 (5)](tower.md)。分子由该四腿 (1)，其中 $v$ 已被 $v_\ell$ 替换，所有异号分离都保持 $c_0$，故至多
$$
           C K_L(p,u)K_L(v_\ell,u) B_L(E_\ell)/\Theta_i,
$$
$E_\ell$ 是 $\{p,v_\ell\}$ 和 $\{u,u\}$ 之间的径向间隙。再用
$$
  T_L(p,v;u,u_\ell)\le K_L(v,u_\ell)
                     +\frac{K_L(p,u_\ell)}{K_L(p,u)} K_L(v,u).
$$
第一项乘 $K_L(v_\ell,u)/W_\ell$ 至多
$$
                   C\epsilon A_i
                           \min(R_\ell/R_i,R_i/R_\ell)^{1/2}
$$
由[两点比 (3)](span.md)的同一 $H_L$ 计算，分母用 $H_L(v,u)\asymp A_i$。第二项内 $K_L(v,u)\lesssim W_i$ 用[去掉两端外的偶极 (2)](crossing.md)，因为 $L$ 在这一对之间没有层，且与 $L$ 的分离仍是 $c_0$。
第二项剩余的比
$$
                 \frac{K_L(p,u_\ell)K_L(v_\ell,u)}{K_L(p,u)W_\ell}
$$
仍用[两点比 (3)](span.md)。在 $s(p),s(u)$ 之间的各层至多付 $C\epsilon$，外面两段各有可和的几何衰减。在这两个半径之间的层，$B_L(E_\ell)$ 由[穿层四腿 (2)](span.md)至多
$$
       C\min(\Lambda_i/\Lambda_\ell,\Lambda_\ell/\Lambda_i)^{1-\eta},
$$
同样可和。因此所有误差至多 $C\epsilon W_i/\Theta_i$。空表主项用[真空四腿 (2)](signal.md)，允许常数依赖 $c_1$，这时最短异号距离至少为 $c R_i$，得 $T_\varnothing(p,v;u,u)\lesssim W_i/\Theta_i$。证明了 (2)。

## 消去背景负端

若 $a=v_i$，则 $K_I(p,v_i)=K_J(p,u_i)/K_J(v_i,u_i)$。若 $a=u_i$，则
$K_I(p,u_i)=F_J(p,v_i;u_i,u_i)/K_J(v_i,u_i)$。由 (2) 即得 (1) 的第一行。

以下对表长归纳第二行。两枚负标签都是外点时直接用[穿层四腿 (1)](span.md)。若 $a=v_i$，同样消去它，变为 $F_J(p,q;u_i,b)/K_J(v_i,u_i)$。若 $b=u_i$，用[穿层四腿 (1)](span.md)中负端重合的 $1/\Theta_i$。其余情形用归纳式。$b=v_i$ 时第二枚改为外点，因为 $W_i\le1$，仍足够。这里负端半径改变至多两倍，且删去一层，故 $B_I$ 至多改变常数倍。

余下可设 $a=u_i=u$，$b$ 不是偶极正端。用[单枚标记的差向交换 (4)](forest.md)，
$$
  F_I(p,q;u,b)\le
     \frac{F_J(p,q;u,b) F_J(p,v;u,u)+F_J(p,q;u,u) F_J(p,v;u,b)}
          {K_J(p,u)K_J(v,u)}.                                      \tag{3}
$$
若 $b=u$，两项相同。第一个因子用普通外点版的负端重合增益，第二因子用 (2)，得到 $\Theta_i^{-2}$。否则首项用归纳式和 (2)，$\alpha_J(b)=\alpha_I(b)$。次项中
$$
  F_J(p,q;u,u)\lesssim \sigma(P) B_I(E)
                          H_I(p,u) H_I(q,u)/\Theta_i ,
$$
因为将 $\{u,b\}$ 缩成 $\{u,u\}$ 只会扩大间隙，从而 $B$ 至多增大常数倍。确实在新增长的两段各用 (2) 式的几何比较，即[穿层四腿 (2)](span.md)，至多再有两个端点上的层。另有
$$
 \begin{aligned}
     F_J(p,v;u,b)
       &\le K_J(p,u)K_J(v,b)+K_J(p,b)K_J(v,u)\\
       &\lesssim W_i H_I(p,b)/\alpha_I(b) .
 \end{aligned}
$$
这里用已证的一腿版于 $v,b$ 和 $p,b$，及
$H_I(p,u)H_I(v,b)\lesssim A_i H_I(p,b)$，即[两点比 (3)](span.md)中传递因子的相乘。代回 (3) 得 (1)。
