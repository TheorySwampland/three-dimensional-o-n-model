# 严格收缩余模时的任意主空间

**研究推导，待复核。** 取[有号层间收缩](fock.md)及[低维片](radial.md)的共同设定。三维最近邻零场单位球面，偶周期磁化率端点先取周期热力学极限，固定有限 $N\ge3$，W 及可积二荷纪录。以下给严格收缩余模时固定实场处的全纯报告强收敛。其应用不要求临界空间在各层的投影满足维数等号。

## 次临界余模的点值

单层写 $M=v^{\mathsf T}Y,\ X=(I-vv^{\mathsf T})Y$。用标准圆复高斯 $z$ 读 $X$ 的各模式。固定 $0<b<1$ 及 $c\in\mathbb R^N$，令
$$
      \Phi^{b}_{R,h,c}(z)=
         \mathbb E
             e^{h\cdot M-|h|^2/2+\mathrm i c\cdot(M-h)+
                                                  \sqrt b\,z^{\mathsf T}X}.
$$
当 $\eta h\to u$ 时，有
$$
      \boxed{\qquad
         \Phi^{b}_{R,h,c}(z)\ \longrightarrow\
            \mathcal L(u)e^{-|c|^2/2}
                 \exp\{\tfrac b2\sum_{j\ge2}\ell_j z_j^{\mathsf T}z_j\}
                    \qquad\text{于 }L^2(d\gamma(z)).
              \qquad}                                             \tag{1}
$$
对全部 $h,c$，左端的二次均值范数至多为 $C_b e^{-c_b|\eta h|^2}$，$c_b>0$。

用两层记 $B=\langle X,X'\rangle,\ W=B+M\cdot M'$，$\Delta=M-M',\ \bar M=(M+M')/2$。将范数平方中的相位去掉，上界为
$$
 \begin{aligned}
       f^{b}_R(h)&=\mathbb E e^{bB+h\cdot(M+M')-|h|^2}\\
        &=\mathbb E
          e^{bW+(1-b)(h\cdot(M+M')-|h|^2)}
                         e^{-b|\bar M-h|^2+b|\Delta|^2/4}.
 \end{aligned}
$$
第一个因子归一后的真实图下，$e^{b|\Delta|^2/4}$ 的期望一致有界，由[两层差 (8)](../duplicate/approach.md#同一场的竖边展开)。而第一个因子的期望有[统一的高斯尾](../largefield/pressure.md#只在线性化主模时通过临界值)。这就给出了范数上界。

对 $b<b'<1$ 同样估计 $f^{b'}_R$。因为 $l_R(h)=e^{-|h|^2/2}\mathbb E e^{h\cdot M}$ 在 $|\eta h|$ 有界的区域有正下界，$e^{bB}$ 在独立两层各自加实场 $h$ 的概率律下一致可积。于是[低维片的全纯报告](radial.md#单层全纯报告)中范数收敛和全纯单项式的证明可逐点使用，给出 (1)。

## 主模的任意临界子空间

固定 $m\ge2$ 层，仍写 $M,X$ 表全体层。取固定实对称主模矩阵 $C\preceq I$，$\lambda_{\max}(C)$ 可以为一。记 $V=\ker(I-C),\ d=\dim V$，各层坐标映射记为 $\pi_i$。
允许对角主模块不为零。取余模矩阵 $S$ 如[有号收缩](fock.md#主模以外的任意收缩)，但要求 $\|S\|_{\rm op}\le b<1$，记余模协方差夹心的二范数极限为 $T$。则
$$
 \boxed{\quad
     \lim_R\eta^d\mathbb E e^{(M^{\mathsf T}CM+X^{\mathsf T}S X)/2}
        =\frac{\det{}_{V^\perp}(I-C)^{-1/2}\det{}_2(I-T)^{-1/2}}
                   {(2\pi)^{d/2}}
             \int_V\prod_i\mathcal L(\pi_i u)\,du .
      \quad}                                                       \tag{2}
$$

先设 $A\prec I$ 固定，$h$ 为所有层的确定主磁场，$\eta h\to u$。令
$$
   J_A(h)=\mathbb E e^{h\cdot M-|h|^2/2+
               ((M-h)^{\mathsf T}A(M-h)+X^{\mathsf T}S X)/2}.
$$
则
$$
   \boxed{\quad
     J_A(h)\longrightarrow
         \det(I-A)^{-1/2}\det{}_2(I-T)^{-1/2}
                                  \prod_i\mathcal L(\pi_i u) .
    \quad}                                                         \tag{3}
$$
另有 $J_A(h)\le C e^{-c|\eta h|^2}$，对 $A$ 在严格次临界紧集内一致。

取 $0<\beta<1$ 使 $\beta I-A\succ0$。令 $w,c$ 为独立实高斯，协方差为 $\beta I,\ \beta I-A$。再在余模取独立于它们的联合圆复边缘 $Z$，$\mathbb E ZZ^{\mathsf T}=S/b,\ \mathbb E ZZ^*=I$。
直接积分得
$$
        J_A(h)=\mathbb E_{w,c,Z}
             e^{|w|^2/2+\mathrm i c\cdot w}
                  \prod_i\Phi^b_{R,h_i+w_i,c_i}(Z_i).
$$
由 (1) 和[联合复高斯收缩 (2)](fock.md#一个有限维的复高斯估计)，各层可逐个换成 (1) 右端。$\beta<1$ 使 $e^{|w|^2/2}$ 可积，再用 $e^{-c_b\eta^2|h+w|^2}\le e^{-c_b\eta^2|h|^2/2+c_b\eta^2|w|^2}$ 得全局上界。高斯积分给 (3)，余模部分按[有限模式逼近](fock.md#同时收缩和求导)取极限。以上也允许 $A$ 随图趋于严格次临界矩阵，$c$ 以同一个标准高斯作连续线性变换，(1) 中相位参数趋于固定值即可。

取 $A=C-\Pi_V$，则 $A\prec I$，在 $V$ 上为零。在 (2) 左侧把 $e^{|\Pi_V M|^2/2}$ 作标准实高斯积分，未取极限的量就是
$$
                   (2\pi)^{-d/2}\int_V J_A(u/\eta)\,du .
$$
用 (3) 及其上界即得 (2)。
