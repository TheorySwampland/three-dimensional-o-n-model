# 两枚保球点的全角似然与相位赔率只差有指数尾的一项

**伸缩不动磁聚点上的研究推导，待复核。** 用[同侧与异侧点对](phasecap.md#结论)的 $s=l\rho^n,S=1/l$、$u_s,u_S$ 和归一根积律 $\Sigma=\Sigma_{s,S}$。这些量都在同一物理荷 $\chi$ 的角图中。$A_n=(c,t)$ 为相应的完整扩张表，$Y_n=\frac12\log(d\bar p_n/dp_n)$ 是该表上的半对数赔率。令
$$
                     Z=\log(u_s/u_S).
$$
注意角图中两份平方律 $\mu_s,\mu_S$ 与 $\Sigma$ 等价，且 $Z$ 为两份平方律对数密度比的一半。

## 结论

有 $C,\epsilon>0$，一致于 $n$，使
$$
          \boxed{\qquad E_\Sigma\exp(\epsilon|Z-Y_n|)\le C.\qquad} \tag{1}
$$
另有两份平方律投到 $A_n$ 后的 Hellinger 亲和满足
$$
        k(s,S)\ \le\
            \int\sqrt{d\mu_s^{A_n}\,d\mu_S^{A_n}}
                                  \le C k(s,S) .                    \tag{2}
$$
换言之，这个环的相位表保留了整个角图的亲和尺度。这里只在根积律下比较对数密度，不是逐个真空记录的误差界。

## 两端分别只换一个真空向量

在原时间 $\tau=\pm s$ 放一对反射共轭正底点，内球总荷为零，$\tau>0$ 的内点有荷 $-\chi$。由[换轴 (1)](phaseturn.md#换轴)，
$$
      \mu_s^{A_n}=\tau_\chi \gamma_{\Omega,\xi;n},\qquad
      \mu_S^{A_n}=\gamma_{\zeta,\Omega;n} ,
                                                                    \tag{3}
$$
其中 $\gamma_{w,u;n}(F)=\langle w,T_{0,n}(F)u\rangle$，$\xi,\zeta$ 是物理零荷上的固定范数有界向量。确实第一式在平面读 $F^{-\chi}$ 得到未平移的 $\gamma$，故测度须平移 $\chi$。$\xi$ 是在内球单位下 $\pm l e_0$ 两点的球内向量乘以 $(2l)^{2d}$，两点对真空的配对被定成一。第二式的反射点对全在外球，$\beta=0$，用球反射得到 $\zeta$。两向量范数不随 $n$ 变化。

在 $p_n,\bar p_n$ 上分别记
$$
                 f=\frac{d\mu_S^{A_n}}{dp_n},\qquad
                 g=\frac{d\mu_s^{A_n}}{d\bar p_n}.
$$
绝对连续性可从[自然正锥](naturalend.md#自然锥上的作用)按任意向量分解，等价性也直接由 $\Sigma$ 在 $A_n$ 上的边缘 $\sigma_n^+\sim p_n$ 推出。令 $Q_n=e^{and}\sqrt{p_n\bar p_n}$。则
$$
       \int(\sqrt f+\sqrt g+\sqrt{fg})\,dQ_n\le C.                    \tag{4}
$$
确实 $\xi,\zeta$ 在自然实空间上的实部分别以正部上盖即可，因为其测度本身非负。投到自然锥不增范数。三项分别更换一、二个真空端点，故由[逐个更换 (2)](naturalend.md#更换一个端点)和[固定倍数界 (1)](rootbound.md#结论)得到 (4)。最后一项给 (2) 上界，因 $k(s,S)\asymp e^{-and}$。下界为投影单调性。

## 投影内外的两项损失

写 $\nu=\nu_n$、$\sigma=\sigma_n^+$，$R=d\nu/dQ_n$，$W=d\sigma/d\nu$。按[密度尾](rootentropy.md#结论)及[点对的相互比较 (1)](phasecap.md#结论)，$\log R,\log W$ 在 $\nu$ 下都有一致的两向指数尾，通过 $W$ 的 $1+\epsilon$ 阶矩也在 $\sigma$ 下成立。(4) 结合 $R$ 的二阶矩给 $f,g$ 在 $\nu$ 下的 $1/4$ 阶矩，故两者的正对数在 $\sigma$ 下有一致指数尾。另一方面，将 (2) 的投影单调性用于每一个子事件，而非只用于总质量，得
$$
               k(s,S) W R \le e^{-and}\sqrt{fg}
                                         \qquad Q_n\text{ 几乎处处}.
$$
所以 $\log f,\log g$ 的负尾也在 $\sigma$ 下有一致指数上盖。投影后的半对数似然
$$
          Z'=\tfrac12\log\frac{d\mu_s^{A_n}}{d\mu_S^{A_n}}
                         =Y_n+\tfrac12\log(g/f)
$$
与 $Y_n$ 只差上述误差。

再对 $\Sigma$ 投到 $A_n$ 时用[根积条件尾 (5)](bayesphase.md#上盖)。或直接由换律得
$$
          E_\Sigma e^{Z-Z'}=E_\Sigma e^{Z'-Z}
              =\frac{\int\sqrt{d\mu_s^{A_n}\,d\mu_S^{A_n}}}{k(s,S)}
              \le C .
$$
两项合并即得 (1)。本步也表明在完整角图中先将 $Z$ 换到扩张表以后，误差的指数矩可取到一阶。
