# 真实活动平面的双重指数上盖

研究推导，待复核。取[真实活动平面](scale.md)的三、四分量模型。若
$$
              M(\beta,\beta-q_*,0)=0,\qquad 0<q_*<\beta ,
$$
则对任一固定 $0\le q<q_*$ 存在 $c,\epsilon,\rho>0$，使充分小的正 $h,b$ 满足
$$
 \boxed{\begin{aligned}
         M\big(\beta+c[\log\log(1/h)]^{-1/\epsilon},
                                \beta-q,h\big)&\le h^\rho,\\
               M(\beta+b,\beta-q,0)&\le\exp[-\exp(c b^{-\epsilon})].
 \end{aligned}}                                                     \tag{1}
$$
原模型 $m_*(\beta+b)$ 和在原 $\beta,\beta-q$ 零场表上只增强活动角键的冻结磁化平均也有第二行的上界。$\epsilon$ 是某个充分小的正常数。不要求原温度已经在发散集，仍未得到固定温差。

取[高度传播 (1)](height.md#新尾界)的 $\epsilon>0$，在边长最接近 $h^{-4}$ 的偶周期上取 $2h$ 场，
$$
        L=\lceil C_1\log(1/h)\rceil,\qquad
             k=\lceil (2\log\log(1/h))^{1/\epsilon}\rceil .
$$
于是 $k\le L\le\exp(k^\epsilon)$。$C_1$ 充分大且 $a=64$ 时，该处两个绝对余项乘周期体积后仍至多 $h^{12}$。这替代了[原来传递](scale.md#传递)中选 $L,k$ 的一步。固定 $q<q_1<q_*$，有限周期
$$
      \partial_\gamma M_\Lambda
                   \le C k(-\partial_K M_\Lambda)+h^{12}
$$
沿同时增大 $\gamma,K$ 的线段使用，允许活动强度增加 $(q_1-q)/(2Ck)$。再用两侧体压强割线与[原温小场正幂](../loading/plane.md#结论)便得第一行。第二行取 $h=\exp[-\exp(c_1 b^{-\epsilon})]$，$c_1$ 足够小，再减小常数即可。其余两量仍由被动减键和先冻结再增强的单调比较得到。

因此只要存在有序右邻 $b_i\downarrow0$ 且
$$
     \log\big(2+\log(1/m_*(\beta+b_i))\big)=b_i^{-o(1)},
$$
就在该 $\beta$ 的任意严格被动减键下有活动平面磁化。若 (A) 成立而右邻有序，这个双对数必须至少有固定逆幂的增长。此处 (A) 即本页最初的零磁化条件。
