# 完整相位律和同侧或异侧正底对的比较

**伸缩不动磁聚点上的研究推导，待复核。** 取物理荷 $\chi$、正单位底态 $v$ 和底能 $d$。令 $a=-\log\rho$，$0<\rho<1$，在 $b=\rho^n$ 至 $1$ 的开环上取完整扩张表 $A_n$。记真空律、平移真空律和平稳带荷律分别为 $p_n,\bar p_n=\tau_\chi p_n,\nu_n$。时间沿垂直于这张面的轴，负侧对应右槽。固定 $0<l<1/4$，令
$$
           s=l b,\qquad S=1/l,\qquad
           u_t=L_t v,\qquad \mu_t=u_t^2 q.
$$
$L_t$ 是长度放大 $t$ 的酉，$q$ 是任一兼容的真实角底测度，$\mu_t$ 是 $\tau=-t$ 处一枚正底热向量的平方律。各份扩张表在物理角图中按原始内盘实施者读取。

## 结论

在 $\tau=-s$ 放 $V_\chi$，在 $\tau=-S$ 或 $+S$ 放 $\overline V_\chi$。两种点对在原时间零面直接读取 $A_n$ 的归一化概率分别记为 $\sigma_n^-,\sigma_n^+$。**两者都与 $\nu_n$ 互相有固定幂次上盖，常数与 $n$ 无关**。更准确地，对某个固定 $\epsilon>0$ 有
$$
   \boxed{\qquad
      \sigma_n^\pm\sim\nu_n,\qquad
      E_{\nu_n}\left[
        \left(\frac{d\sigma_n^\pm}{d\nu_n}\right)^{1+\epsilon}
        +\left(\frac{d\sigma_n^\pm}{d\nu_n}\right)^{-\epsilon}
                    \right]\le C.
          \qquad}                                                 \tag{1}
$$
同侧点对使用普通真空角坐标，异侧点对使用物理荷 $\chi$ 的角坐标。后者是
$$
       d\Sigma_{s,S}=\frac{u_s u_S}{k(s,S)}\,dq,\qquad
        k(s,S)=\langle u_s,u_S\rangle
               =\left(\frac{2\sqrt{sS}}{s+S}\right)^{2d}            \tag{2}
$$
在 $A_n$ 上的像。另有
$$
     \boxed{\qquad
        \nu_n\sim p_n,\qquad
        E_{p_n}\left[
            \left(\frac{d\nu_n}{dp_n}\right)^{1+\epsilon}
          + \left(\frac{d\nu_n}{dp_n}\right)^{-\epsilon}
                \right]\le C e^{Cn}.
          \qquad}                                                 \tag{3}
$$
特别无需先选一对不能分解的荷。下文的 $\epsilon$ 可在有限次合成时减小。

## 径向两端的正密度

用[带相位换轴 (1)](phaseturn.md#换轴)于上述固定点对。内点在负侧，故右端读数用 $F$ 本身。内端径向向量为 $b^{-d}v_z$，$z=-l e_0$，$v_z=e^{z\cdot P}v$；外端向量为 $S^{-2d}v_{w_\pm}$，$w_\pm=\pm l e_0$。这由[球内点和球面反射](../copy/fusion.md#球内向量)得到，$\overline V_\chi$ 的球反射标签为 $V_\chi$。按两点总质量归一后，对有界 $F$ 有
$$
       \sigma_n^\pm(F)=
        \frac{\langle v_{w_\pm},\,e^{and} T_{\chi,n}(F)v_z\rangle}
             {\langle v_{w_\pm},\, e^{-an(D_{\rm p}-d)}v_z\rangle}.
                                                                    \tag{4}
$$
分母是 $(1\pm l^2 b)^{-2d}$，由[球内核 (1)](../fixed/weight.md#积分与保测变换)即得，且有两个正常数界。对异侧，原时间的两向量分别是 $(2s)^{-d}u_s$ 和 $(2S)^{-d}u_S$，得 (2)。对同侧，右侧向量是一枚总荷为零的正底词，左槽是真空；原格上的正积分和物理测度吻合，由[真实角强实现](signedpower.md#从两份真预测到同一荷)或[保正切口](../fixed/bright.md#各个物理荷的真壁读数)逐板取极限。

用[真实角热链](phasemarkov.md#结论)，(4) 相对于平稳带荷律的密度就是首末角状态上
$$
                 \frac{v_{w_\pm}(\xi)}{v(\xi)}
                    \frac{v_z(\zeta)}{v(\zeta)}
$$
乘分母的倒数，再给整段报告作条件平均。首末状态的边缘都为 $v^2 q$。据[同一物理荷上的相对矩 (1)](signedpower.md#结论)，各比值严格正，有超过二阶的矩和固定负矩。由 Cauchy 和 Jensen，即得 (1)。两端无需独立。

## 比到原真空

在原时间同侧点对中，将位置 $-s$ 沿轴移到 $-1$，另一点 $-S$ 固定。全过程在原平面一侧。由[靠近平面的一枚点 (2)](anglecost.md#靠近平面的一枚点)，前后在整张真平面上的事件概率满足
$$
                P_1(E)\le C e^{-cJ}+e^{CJ}P_2(E),
                   \qquad J\ge C_0(1+n)
$$
及反向式。两次实验的总质量及倒数都在固定紧区间内。移动后的位置固定，按[分室总荷相同的幂次比较](sectorpower.md#结论)和真空有双向固定幂次上盖。合并所得两向幂次上盖只付 $Ce^{Cn}$。这些估计允许原格上的任意真平面事件，故逐个有限磁分箱使用，再投到整份扩张表即可。

最后，互相的幂次上盖和某个 $1+\epsilon$ 阶的两向密度矩等价，允许减小 $\epsilon$，见[事件门槛积分](portprice.md#从选路到矩)。对 (1) 的同侧情形作一次合成得到 (3)。异侧点对在原时间整面上的总荷不同，不能直接与真空整面作此比较；(1) 是在本环的扩张表上得到的。
