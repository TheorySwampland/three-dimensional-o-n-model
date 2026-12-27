# 只用真实分数的条件方差逆

**研究推导，待复核。** 接[外端分数](../sixshell/response.md)、[孙位下的单档正底](stage.md#条件核有共同正底)及[真实壁上的乘子](hidden.md#当前真实壁上的乘子)。这里从头到尾用真实 $P$ 作参考。允许在已选的单格前缀上直接指定一条跨真壁转移，不改 $W$ 的条件律。给出外移一次以后的实际小量，并明确保留以前一份隐藏乘子的限制。

## 允许的转移

记 $S_A=dD_A/dP_A$，$\tau_A=S_{A,Z}-S_A$，$Z$ 为不变的外端。给定 $B,Z$，其中 $B$ 为一条预定前缀，拟增读一枚 $U$。本节以 $E$ 表给定 $B,Z$ 的真实平均。写
$$
          p_u=P(U=u\mid B,Z),\qquad
               \Delta=\tau_{B,U}-\tau_B .
$$
$C=(B,U,W,V)$ 包含[追加先决](hidden.md#追加先决)，$W$ 为当前两代输入，$V$ 分本地私有补读和外部 $V_{\rm ext}$。于是 $\tau_C$ 不读 $U$ 或本地私有补读。取隐藏变量 $\xi$，给定 $B,Z,W,V_{\rm ext},\xi$ 后生成 $U$ 的核仍为 $L_u\ge\kappa_*$。设 $G$ 为任意旧乘子，可读隐藏资料或整个新端，也可以是一份已经带参考密度的乘积。记
$$
              s_u=p_u E G-E[G\mathbf1_{\{U=u\}}],\qquad
                                \sum_u s_u=0 .
$$

只要能选给定 $\xi$ 后的一列 $a_u(\xi)$，使
$$
              \sum_u a_u=0,\qquad E a_u=s_u ,
$$
就可令 $h=a_U/L_U$。于是有
$$
     \boxed{\quad
       E[G\Delta]=E[h(\tau_C-\tau_{B,U})]+E[G]\,E[\Delta].
       \quad}                                                       \tag{1}
$$
事实上 $E[h\mid W,V_{\rm ext},\xi,B,Z]=0$，且 $E[h\mathbf1_{\{U=u\}}]=s_u$。故 $E[h\tau_C]=0$，而 $-E[h\tau_{B,U}]=E[(G-EG)\Delta]$。末项的 $E[\Delta]$ 正是[真实分隔项 (1)](../sixshell/response.md#外端与分数)在 $\Pi=P$ 时的 $-e_B$。若为一整串前缀 $B_i=(F,U_{<i})$，对同一份 $G$ 用 $\tau_{F,U_1,\ldots,U_m}-\tau_F=\sum_i\Delta_i$，逐次用 (1) 即可。各项的 $C$ 都可以不同，只要保留相应的本地私有核条件。

## 条件方差的逆

令 $m_u=P(U=u\mid B,Z,\xi)$，故 $m_u\ge\kappa_*$，$E m=p$。取
$$
            D_m=\operatorname{diag}(p)-E[m m^\mathsf T].
$$
它在常数的商上有固定的正下界。确实
$$
            v^\mathsf T D_m v
               = E\operatorname{Var}_{m}(v)
               \ge \kappa_*\inf_{c\in\mathbb R}\sum_u(v_u-c)^2 .
$$
取和为零的唯一 $k$ 满足 $D_m k=s$，选
$$
                  a_u(\xi)=m_u(k_u-m\cdot k).
$$
显然 $\sum a_u=0$，$E a=s$。有
$$
     \|k\|_\infty\le\kappa_*^{-1}\|s\|_1,\qquad
            |h|\le2\kappa_*^{-2}\|s\|_1,\qquad
            \|s\|_1\le 2 E|G| .                                    \tag{2}
$$

在已给 $U$ 后，尚不读取任何内部新资料时，可以把 $h$ 换为给定 $\xi,B,Z,U$ 的真实条件平均。事实上
$$
        E_P[h\mid \xi,B,Z,U]=a_U/m_U=k_U-m\cdot k .
$$
若 $\xi$ 含有真外壁以及所用的全部外侧资料，壁内公共报告已在 $B$ 内，则 $m$ 就是给壁的局部核。对任一只读 $B,Z$ 的参考预测 $\nu$，
$$
                k_U-m\cdot k=(k_U-\nu\cdot k)+(\nu-m)\cdot k .    \tag{3}
$$
在新的外侧增量上，第一项为以前已给的量，只需乘该增量的真实分隔项。第二项的模至多 $\kappa_*^{-1}\|s\|_1\|m-\nu\|_1$。取 $\nu$ 为[切口内的自由预测](../adaptive/local.md#真实后验里的本地量)即得一份真实局部小量。该式仍保留 $s$ 是上一乘子的条件配对这一事实，没有将 $s$ 当作局部变量。如下一次激活之前已有本地新读数，仍可用 (1) 中给出的 $h$ 本身，但不能把它对这些新读数的作用换成 (3)。

## 保留旧乘子的一份分拆

若 $G$ 已由 $\xi,B,Z$ 给定，另有一种 $a$。记
$$
  e=m-\nu,\qquad \bar e=p-\nu,\qquad
  k_u=(E G)\frac{\bar e_u}{p_u},\qquad
                a_u=m_u k_u-G e_u-\nu_u\,(m\cdot k).
$$
逐值求和为零，且 $p\cdot k=0$，故
$$
             E a_u=(E G)(p_u-\nu_u)-E[G(m_u-\nu_u)]
                        =s_u .
$$
这仍给 (1)。离开本格时，可用的实际乘子为
$$
           \frac{a_U}{m_U}=k_U-G\frac{e_U}{m_U}
                            -\frac{\nu_U}{m_U}(m\cdot k).
$$
以 $k_U-\nu\cdot k$ 为公共的可读项，余下
$$
     -G\frac{e_U}{m_U}+E_1,\qquad
            E_1=\frac{e_U}{m_U}(m\cdot k)-e\cdot k,
         \qquad
       |E_1|\le C_b\|e\|_1\, E|G|\, E\|e\|_1 .                    \tag{4}
$$
前项按逐样本保留了旧 $G$。将旧值换为条件平均的误差仍乘本次的实际小量，另多一次条件平均的小量。若 $G$ 本身只是 $B,Z$ 可读，则 $s=0$，从一开始用 $a=0$ 即可。

(3) 和 (4) 是两种不同的取法。它们都只在当步的真实律上运算，因而没有改动参考后较深层私有核的相容性问题。(4) 没有单独推出跨许多时刻的乘积小量。先前真实壁上的小量若在 $E|G|$ 中又变为条件预测，仍须估计这一项。
